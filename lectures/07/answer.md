# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "brxEawySDbKyPxuBaYHMWxOTTst568fAsfmeVyulcu0="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E12S87XKB0MYH0
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-10T09:15:58.537000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 Using model: us.amazon.nova-lite-v1:0
2026-12-10T09:15:59.308000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to let me know. Whether it's about science, technology, history, or something else, I'm here to help."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 52, "totalTokens": 53, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-10T09:15:59.310000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 REPORT RequestId: b6c6971e-2ddb-4296-881d-06ff308a4d6f	Duration: 2576.59 ms	Billed Duration: 2984 ms	Memory Size: 128 MB	Max Memory Used: 90 MB	Init Duration: 406.42 ms
2026-12-10T09:16:10.313000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 Using model: us.amazon.nova-lite-v1:0
2026-12-10T09:16:11.229000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 Bedrock response: {"output": {"message": {"content": [{"text": "クラウドコンピューティングは、インターネットを通じて計算リソースやデータストレージを提供するサービスです。これにより、ユーザーは自社のサーバーを所有・管理する必要なく、必要な時に必要な分だけリソースを利用できます。柔軟性とコスト効率の高さが特徴で、ビジネスや個人の両方にとって利便性が高くなっています。これにより、開発から運用までが効率化され、イノベーションが促進されます。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 78, "outputTokens": 106, "totalTokens": 184, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-10T09:16:11.237000+00:00 2026/12/10/[$LATEST]b79c412a6e4e408b9cfdb2ed242bcf34 REPORT RequestId: 634bb70d-14c5-4fc1-98c1-ac10674920ff	Duration: 923.82 ms	Billed Duration: 924 ms	Memory Size: 128 MB	Max Memory Used: 90 MB
```

- 気づき・疑問：CloudFrontの作成に3分20秒を要した。初回と2回目でLambdaの実行時間に差があり、初回にはコールドスタートが観測された。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2（2-1・2-2ともに完了）
- やったこと：workshop3上に専用実行環境を構築し、TerraformによってAWS上にチャットアプリをデプロイした。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

  - 動作：英語・日本語の質問に正常応答した。
  - モデル：us.amazon.nova-lite-v1:0
  - 入力トークン：1、78（平均39.5）
  - 出力トークン：52、106（平均79）
  - Lambda実行時間：2576.59ms、923.82ms
  - 初回Init Duration：406.42ms
  - 公開範囲：Cognitoによる利用者制限、自己登録禁止、
    S3直接公開禁止、HTTPS、未認証APIアクセスは401。
  - 構成：CloudFront、S3、Cognito、API Gateway、
    Lambda、Bedrock、CloudWatch Logs。
  - 月額試算：100人×10回×20日＝20000回。
    入力$0.06/M tokens、出力$0.24/M tokensとすると、
    20000×(39.5×0.06＋79×0.24)/1000000
    ＝$0.4266/月。
  - 上記は2回の実測による推論費用の概算。
    その他のAWSサービス料金は含まない。
  - 料金参照：https://aws.amazon.com/bedrock/pricing/

- AI ツールを使った箇所と、自分で確かめた範囲：ChatGPTを手順作成、planレビュー、ログ分析、解答整理に利用した。コマンド実行、AWS認証、ブラウザ操作、応答および実行結果の確認は自分で行った。
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：LambdaのmaxTokensを512から64に変更し、生成量の制約が処理時間・費用・回答品質に与える影響を検証した。
- plan の差分（最後の行と、変わるリソース）：Plan: 0 to add, 1 to change, 0 to destroy. aws_lambda_function.chatのsource_code_hashのみ実質的に変更。
- 変更の前後の結果（同じ質問での違い）：

  質問：クラウドコンピューティングとは何ですか？
  利点と注意点を含めて200字程度で説明してください。

  モデル、temperature、topP、会話履歴の条件を固定し、
  AWS CLIからLambdaを直接呼び出した。
  各条件でウォームアップ1回、評価3回を実施した。

  | 指標 | 変更前512 | 変更後64 | 復旧後512 |
  |---|---:|---:|---:|
  | 平均入力トークン | 28 | 28 | 28 |
  | 平均出力トークン | 208 | 64 | 182.33 |
  | 平均実行時間(ms) | 1537.30 | 723.47 | 1320.27 |
  | 自然終了率 | 100% | 0% | 100% |
  | 上限打ち切り率 | 0% | 100% | 0% |
  | 月額推論費用(USD、2万回) | 1.0320 | 0.3408 | 0.9088 |

  64トークン版は平均実行時間が52.9%短縮し、
  推論費用が67.0%減少した。
  一方、全回答が途中で終了し、注意点への言及がなかった。
  512トークン版も指定文字数を超える回答があった。
  APIの正常動作だけでは回答品質を保証できない。
  デプロイの承認条件には生成終了理由や回答内容も必要である。
  なお、各3試行のため統計的な一般化は行わない。

- 戻し方と、戻した結果：

  maxTokensを512に戻し、変更計画を確認して再デプロイした。

  - Plan: 0 to add, 1 to change, 0 to destroy.
  - Apply complete! Resources: 0 added, 1 changed, 0 destroyed.
  - CODE_HASH_RESTORED: PASS
  - 復旧後の全試行でend_turnを確認。
  - Terraformの構成差分なし。
  - IMPLEMENTATION_RESTORE: PASS


### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Gemini API（gemini-3.5-flash-lite）。LambdaからHTTPSで接続した。
- API の仕様（認証・リクエストとレスポンスの形）：

  - generateContent APIを使用。
  - 認証：x-goog-api-keyヘッダー。
  - 入力：contents、parts、generationConfig。
  - 会話履歴のassistantをmodelに変換。
  - 出力：candidatesのcontent.parts。
  - トークン数：usageMetadata。
  - Python標準ライブラリurllib.requestを使用。
  - HTTPタイムアウトは20秒に設定。

- API キーの渡し方：

  AWS Secrets Managerにキーを登録し、
  LambdaのIAMロールには対象シークレットだけの
  GetSecretValue権限を追加した。
  TerraformにはARNのみを渡し、
  キー本体をコードやstateに保存しない構成とした。

- 観測した失敗と、その原因・修正の根拠：

  Gemini APIの接続エラーは観測されなかった。
  ブラウザでの入力ミスにより再試行したが、
  システムエラーではない。

  原状復帰時にはZIPハッシュの不一致を観測した。
  Git上のソース内容は一致していたが、
  umask 077でのgit restoreにより
  index.pyの権限が644から600に変化していた。
  ZIP内のファイル属性を確認し、
  chmod 644で初回のZIPハッシュに復元できた。
  ソースの一致だけでなく、ビルド成果物の
  一致を検証する重要性を確認した。

- 動作の結果（Lambda のログなど）：

  Plan: 1 to add, 1 to change, 0 to destroy.
  Apply complete! Resources: 1 added, 1 changed, 0 destroyed.

  ブラウザから3問を送信し、再試行分を評価対象とした。

  | 質問 | 入力tokens | 出力tokens | 実行時間(ms) | 終了理由 |
  |---|---:|---:|---:|---|
  | 桃太郎 | 9 | 75 | 933.94 | STOP |
  | 動物について | 96 | 31 | 540.48 | STOP |
  | クラウド | 152 | 83 | 15003.11 | STOP |

  全試行でGeminiの正常終了を確認した。
  会話履歴の蓄積に伴い入力トークン数が増加した。
  外部APIの応答時間には大きな変動があったが、
  遅延原因は今回のログからは特定できない。

- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

  - Plan: 0 to add, 1 to change, 1 to destroy.
  - Apply complete! Resources: 0 added, 1 changed, 1 destroyed.
  - ORIGINAL_ZIP_HASH: PASS
  - CODE_HASH_RESTORED: PASS
  - NO_CHANGE_CHECK: PASS
  - Using model: us.amazon.nova-lite-v1:0
  - HTTP_STATUS: 200
  - MODEL_RESTORE: PASS
  - BEDROCK_RESPONSE: PASS

  復旧後はAWS CLIからLambdaを直接呼び出して
  推論成功を確認した。
  Gemini用IAMポリシーは削除済み。
  Secrets Manager本体は最終片付け時に削除する。


### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：

  - Greenの観測件数3件以上。
  - APIエラー0件。
  - 生成上限による打ち切り0件。
  - 回答に定義・利点・注意点を含む。
  - 平均実行時間がBlueの2倍以内。
  - コールドスタートは速度比較から除外する。
  - 基準未達の場合はBlueに切り戻す。

- 2-1 Green の変更：

  Blue（Version 1）：Nova Lite
  Green（Version 2）：Nova Micro

  モデル以外の生成設定は変更しない。
  Lambda alias liveでBlue 90%、Green 10%に振り分ける。

- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：

  | 段階 | add | change | destroy |
  |---|---:|---:|---:|
  | エイリアス導入 | 3 | 3 | 2 |
  | カナリア | 0 | 2 | 0 |
  | 全面切り替え | 0 | 1 | 0 |
  | 切り戻し | 0 | 1 | 0 |
  | ドリフト解消 | 0 | 1 | 0 |

  エイリアス導入時の削除2件はAPI Gatewayの
  デプロイとLambda呼び出し権限の置き換えである。

- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：

  同一質問、会話履歴なしで30回呼び出した。

  | 指標 | Blue | Green |
  |---|---:|---:|
  | 観測件数 | 24 | 6 |
  | エラー | 0 | 0 |
  | 自然終了 | 24 | 6 |
  | 平均出力tokens | 180.54 | 181.33 |
  | Warm測定件数 | 23 | 5 |
  | 平均Warm実行時間(ms) | 1237.35 | 993.02 |

  実測の振り分けは80対20となった。
  小規模な確率的振り分けであり、
  設定値90対10とのずれだけでは異常と判断しない。
  Greenの平均実行時間は約19.7%短かった。

- 2-1 切り替えたか、切り戻したか、その理由：

  Greenの6回答すべてに定義・利点・注意点が含まれ、
  文として完結していた。
  事前基準を満たしたため全面切り替えを実施した。
  切り替え後の30回すべてでVersion 2への振り分けと
  正常応答を確認した。

  その後、切り戻し実験としてVersion 1へ復帰した。

  なお、単一質問による小規模評価であり、
  モデル性能全般の優劣は主張できない。
  指定した200字程度を超える回答も改善点である。

- 2-1 切り戻しにかかった時間：

  - Terraform apply：11.838秒
  - Lambdaの正常応答確認まで：18.854秒
  - ExecutedVersion：1
  - HTTP status：200

  plan作成時間とブラウザ経由の確認時間は含まない。
  コードの再ビルドやLambda本体の再デプロイは不要だった。

- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：

  AWS CLIでエイリアスをVersion 2へ直接変更した。
  Terraform側のstable_versionは1のままとした。

  terraform planでfunction_versionの2から1への
  変更が検出された。

  Plan: 0 to add, 1 to change, 0 to destroy.

  Terraformの構成定義を正本とし、
  applyでVersion 1に復帰した。

  - ALIAS_RESTORE: PASS
  - NO_CHANGE_CHECK: PASS
  - DRIFT_RECOVERY: PASS

  緊急時の直接操作とIaC管理を両立するには、
  操作後に構成ドリフトを解消する必要がある。

  また、Saved plan is staleによる適用停止を経験した。
  再適用せず実環境と構成定義を照合し、
  エイリアス導入済みで差分がないことを確認した。

  全面切り替え後の検証では呼び出し側のJSON生成ミスも
  発生したが、json.dumpsによる修正後に30回成功した。
  これはモデル側の推論障害とは区別した。

  ChatGPTを手順・検証コードの作成とレビューに利用し、
  コマンド実行と各段階の確認は人間が行った。

- 2-2 使った AI と、指示（貼り付け）：

  Claude Code 2.1.346をworkshop3で直接起動した。
  Manual modeを使用し、自動承認は禁止した。
  ChatGPTも指示の作成と承認対象のレビューに利用した。

  主な指示（原文抜粋）：

  > GreenはNova Lite、maxTokens 16とする。
  > Blueとの差は生成トークン上限だけとする。
  > カナリア比率は10%。
  > 最初に30回測定し、Greenが3件未満なら
  > 追加で30回測定する。最大60回とする。

  デプロイ前、カナリア評価後、切り戻し前の
  3段階で人間の承認を要求した。
  APIエラー、生成終了理由、回答の完結性、
  内容、実行時間を評価基準とした。
  証拠不足の場合は合格としないよう指示した。
  承認済みplanのみ適用し、秘密情報の出力、
  自動承認、destroy、state操作を禁止した。

- 2-2 ① デプロイの報告と、自分の判断：

  AIはmaxTokensを512から16に変更し、
  Nova Liteの新バージョンを10%投入する
  Terraform planを作成した。

  Plan: 0 to add, 2 to change, 0 to destroy.

  実行先、変更対象、planのSHA256を確認した。
  個人情報のマスク、不要な設定ファイル複製の禁止、
  エラー時の停止処理を追加指示した。
  修正後、承認①を与えた。

- 2-2 ② カナリアの状況の報告と、自分の判断：

  | 指標 | Blue(v1) | Green(v3) |
  |---|---:|---:|
  | 観測件数 | 26 | 4 |
  | APIエラー | 0 | 0 |
  | 自然終了 | 26 | 0 |
  | 生成打ち切り | 0 | 4 |
  | 平均出力tokens | 184.31 | 16 |
  | 平均Warm実行時間(ms) | 1487.09 | 455.11 |

  全30件でHTTP 200かつsuccess=trueだったが、
  Greenの4回答はすべて途中で打ち切られた。
  定義・利点・注意点を含む完結した回答という
  品質基準を満たさなかった。

  AIは切り戻しを提案した。
  人間もこの判断を承認し、承認②を与えた。
  ただし、復旧はエイリアスの変更だけに限定し、
  Lambda本体を更新しないよう追加指示した。

- 2-2 ③ 切り替えの報告と、自分の判断：

  Plan: 0 to add, 1 to change, 0 to destroy.

  エイリアスのrouting_configだけを解除する
  planであることを確認し、承認③を与えた。

  - apply所要時間：11.6秒
  - Version 1への100%振り分け
  - 復旧後の正常応答：10/10件
  - 全件end_turn
  - Terraform構成差分なし

  保存された実測データを別途照合した。

- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

  AIの提案に対する人間のレビューにより、
  以下の問題を発見し、実行前に修正させた。

  - メールアドレスのマスク漏れ。
  - tfvarsの不要な複製。
  - pipefailの不足と公開URLのマスク不足。
  - 測定スクリプトの成功判定の不足。
  - 置換パターンの不一致による事前チェック停止。
  - 切り戻し時の不要なLambda本体の更新提案。
  - 長すぎてレビュー困難なコマンドの分割。

  AIは3段階の承認ゲートで停止し、
  品質劣化を検出して適切に切り戻しを提案した。

  手動実験では人間が個別の操作を実行したが、
  AI委任では人間の役割が実行から監督・判断へ変化した。

  ただし、人間による確認作業は依然として多い。
  承認対象の粒度や報告方法の設計が重要である。
  また、HTTPエラー率だけでなくLLMの回答品質を
  デプロイの承認基準に含める必要性を確認した。


## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：後で行う（発展2の実施後、2026年12月14日までを予定）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：

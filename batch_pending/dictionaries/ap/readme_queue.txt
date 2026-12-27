# ap corrections (27-12-2026) - change_ap_1.txt

- 45 records: keys of alternate headwords that kept only the printed ending (AP#15).
  AP prints "karRaSUlaH, -lam": the ending replaces the end of the word before it.
  In these records the ending was taken as a whole word, or was joined to the
  first member only (karRalam instead of karRaSUlam).
  line 5264    agreRam      -> agrevaRam            (main entry L=260.034, agrevanam)
  line 14144   adriRI       -> adridroRI            (main entry L=986.052, adridroRi)
  line 60302   yAjO         -> avayAjO              (main entry L=5160.001, avayAjaH)
  line 101010  uttaratram   -> uttararAmacaritram   (main entry L=8677.166, uttararAmacaritam)
  line 101030  uttaras      -> uttaravayas          (main entry L=8677.176, uttaravayasam)
  line 103503  udaryaH      -> udakIryaH            (main entry L=8897.024, udakIrRaH)
  line 120323  ftanI        -> ftasadanI            (main entry L=10568.056, ftasadanam)
  line 129217  kaWinakaH    -> kaWinapfzWakaH       (main entry L=11251.020, kaWinapfzWaH)
  line 133457  karakam      -> karakaRwakam         (main entry L=11537.038, karakaRwakaH)
  line 135215  karRalam     -> karRaSUlam           (main entry L=11615.164, karRaSUlaH)
  line 135955  karmakam     -> karmakArmukam        (main entry L=11667.070, karmakArmukaH)
  line 156637  koSakam      -> koSapewakam          (main entry L=13002.044, koSapewakaH)
  line 163048  kzmAyam      -> kzmAvalayam          (main entry L=13478.030, kzmAvalayaH)
  line 176279  golA         -> goSAlA               (main entry L=14268.394, goSAlam)
  line 187963  kam          -> cucukam              (main entry L=15028, cucukaH)
  line 188052  tiH          -> cutiH                (main entry L=15042, cutaH)
  line 207932  tundamfja    -> tundaparimfja        (main entry L=16560.024, tundaparimArja)
  line 228158  nyam         -> dEnyam               (main entry L=17573, dEnam)
  line 236341  DuryaH       -> DurIyaH              (main entry L=18049.004, DurIRaH)
  line 242248  navaram      -> navasaram            (main entry L=18400.092, navasaraH)
  line 246741  nam          -> nidarSanam           (main entry L=18758, nidarSaka)
  line 250612  nirna        -> nirvyaTana           (main entry L=18923.660, nirvyaTa)
  line 259809  pakzatvam    -> pakzapAtitvam        (main entry L=19673.062, pakzapAtitA)
  line 266201  paratA       -> paraBftA             (main entry L=19937.244, paraBftaH)
  line 277327  pAdakam      -> pAdakawakam          (main entry L=21041.090, pAdakawakaH)
  line 277631  pAdakam      -> pAdavezwanikam       (main entry L=21041.214, pAdavezwanikaH)
  line 279922  pArSvalam    -> pArSvaSUlam          (main entry L=21235.070, pArSvaSUlaH)
  line 344182  maDurI       -> maDupurI             (main entry L=25646.186, maDupuram)
  line 352662  mahAja       -> mahAruja             (main entry L=25943.756, mahAruj)
  line 361762  mUtralam     -> mUtraSUlam           (main entry L=26504.072, mUtraSUlaH)
  line 364063  mfduram      -> mfdusAram            (main entry L=26602.072, mfdusArA)
  line 373868  yOvanakam    -> yOvanakaRwakam       (main entry L=27169.032, yOvanakaRwakaH)
  line 374536  raktakA      -> raktavAlukA          (main entry L=27187.192, raktavAlukam)
  line 375865  raRakam      -> raRaraRakam          (main entry L=27248.076, raRaraRakaH)
  line 386266  latAyam      -> latAvalayam          (main entry L=27806.072, latAvalayaH)
  line 389761  leKAyam      -> leKAvalayam          (main entry L=28101.020, leKAvalayaH)
  line 402578  vAjayam      -> vAjapeyam            (main entry L=28862.020, vAjapeyaH)
  line 410220  viwakam      -> viwapewakam          (main entry L=29483.022, viwapewakaH)
  line 421753  pam          -> vizwapam             (main entry L=30471, vizwapaH)
  line 435802  Satanam      -> SatamAnam            (main entry L=31610.156, SatamAnaH)
  line 441225  SAlAram      -> SAlAjiram            (main entry L=31959.020, SAlAjiraH)
  line 441304  SAlinam      -> SAlyodanam           (main entry L=31965.020, SAlyodanaH)
  line 464724  samajam      -> samacaturBujam       (main entry L=33688.068, samacaturBujaH)
  line 464754  samajam      -> samatriBujam         (main entry L=33688.082, samatriBujaH)
  line 464983  tvam         -> samatvam             (main entry L=33689, samatA)
- key only; the printed text does not change. Not compared with the scan: the
  headword line of the main entry is the evidence.
- validated 27-12-2026 against csl-orig main 6fc1ae96 (dry-apply: 0 failed).
  The XML gate was NOT run; it runs at drain time.
- drain-time rule: re-verify against the delivery base first -
      python scripts/august_disposition_audit.py dry-apply --main ap=<ap.txt at origin/main>

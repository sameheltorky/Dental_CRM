
content = r"""
  <!-- SCREEN 5: APPOINTMENTS -->
  <div id="appts" class="screen">
    <div class="ph"><div><h1>&#128197; جدول المواعيد</h1><p>الأسبوع الحالي — 8-13 يونيو 2026</p></div>
      <div class="pa">
        <button class="btn btn-o">&#8592; الأسبوع السابق</button>
        <button class="btn btn-o">الأسبوع التالي &#8594;</button>
        <button class="btn btn-p">+ موعد جديد</button>
      </div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(5,1fr);margin-bottom:16px">
      <div class="sc bl"><div class="si">&#128197;</div><div class="sn"><h3>47</h3><p>اليوم</p></div></div>
      <div class="sc gr"><div class="si">&#10003;</div><div class="sn"><h3>31</h3><p>مؤكدة</p></div></div>
      <div class="sc or"><div class="si">&#9203;</div><div class="sn"><h3>10</h3><p>في الانتظار</p></div></div>
      <div class="sc rd"><div class="si">&#10007;</div><div class="sn"><h3>4</h3><p>ملغية</p></div></div>
      <div class="sc pu"><div class="si">&#128100;</div><div class="sn"><h3>2</h3><p>في العيادة</p></div></div>
    </div>
    <div class="card">
      <div class="ch">
        <div style="display:flex;gap:8px">
          <span class="badge b-ok">&#9632; مؤكد</span><span class="badge b-inf">&#9632; محجوز</span>
          <span class="badge b-ac">&#9632; وصل</span><span class="badge b-er">&#9632; ملغي</span>
        </div>
        <div style="display:flex;gap:8px">
          <select style="font-size:12px;border:1px solid var(--bd);border-radius:5px;padding:4px 8px;direction:rtl"><option>كل الأطباء</option><option>د. مريم الشافعي</option><option>د. كريم منصور</option></select>
          <select style="font-size:12px;border:1px solid var(--bd);border-radius:5px;padding:4px 8px;direction:rtl"><option>كل الفروع</option><option>المعادي</option></select>
        </div>
      </div>
      <div class="cb" style="padding:0;overflow-x:auto">
        <div class="cal">
          <div class="cal-head">
            <div class="cal-hd" style="background:#f8fafc"></div>
            <div class="cal-hd">أحد<br><small style="font-weight:400">8 يونيو</small></div>
            <div class="cal-hd" style="background:rgba(0,119,182,.08);color:var(--ac2)">اثنين &#9733;<br><small style="font-weight:400">9 يونيو</small></div>
            <div class="cal-hd">ثلاثاء<br><small style="font-weight:400">10 يونيو</small></div>
            <div class="cal-hd">أربعاء<br><small style="font-weight:400">11 يونيو</small></div>
            <div class="cal-hd">خميس<br><small style="font-weight:400">12 يونيو</small></div>
            <div class="cal-hd">جمعة<br><small style="font-weight:400">13 يونيو</small></div>
          </div>
          <div class="cal-body">
            <div class="cal-t">09:00</div>
            <div class="cal-c"><div class="ev cf">أحمد سعيد<br>د.مريم — تقويم</div></div>
            <div class="cal-c"><div class="ev sc2">نهال إبراهيم<br>د.كريم — حشو</div></div>
            <div class="cal-c"><div class="ev cf">محمود خالد<br>د.سلمى — زراعة</div></div>
            <div class="cal-c"></div>
            <div class="cal-c"><div class="ev sc2">سارة علي<br>د.مريم — كشف</div></div>
            <div class="cal-c"></div>
            <div class="cal-t">09:30</div>
            <div class="cal-c"><div class="ev cn">علي حسن<br>غياب</div></div>
            <div class="cal-c"><div class="ev cf">هنا محمد<br>د.كريم — تنظيف</div></div>
            <div class="cal-c"></div>
            <div class="cal-c"><div class="ev ci">منى حسين &#10003;</div></div>
            <div class="cal-c"><div class="ev cf">عمر أحمد<br>حشو</div></div>
            <div class="cal-c"></div>
            <div class="cal-t">10:00</div>
            <div class="cal-c"><div class="ev ci">محمود خالد &#10003;</div></div>
            <div class="cal-c"><div class="ev sc2">رانيا سامي<br>كشف</div></div>
            <div class="cal-c"><div class="ev cf">فاطمة أحمد<br>تقويم</div></div>
            <div class="cal-c"><div class="ev sc2">خالد يوسف<br>كشف</div></div>
            <div class="cal-c"></div>
            <div class="cal-c"></div>
            <div class="cal-t">10:30</div>
            <div class="cal-c"></div>
            <div class="cal-c"><div class="ev cf">أمر سعد<br>زراعة</div></div>
            <div class="cal-c"><div class="ev cn">نادر — ملغي</div></div>
            <div class="cal-c"><div class="ev cf">لمياء<br>تبييض</div></div>
            <div class="cal-c"><div class="ev sc2">إياد<br>حشو</div></div>
            <div class="cal-c"></div>
            <div class="cal-t">11:00</div>
            <div class="cal-c"><div class="ev sc2">فاطمة<br>تنظيف</div></div>
            <div class="cal-c"></div>
            <div class="cal-c"><div class="ev cf">أحمد علي<br>متابعة</div></div>
            <div class="cal-c"></div>
            <div class="cal-c"><div class="ev cf">سلوى<br>زراعة</div></div>
            <div class="cal-c"></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 6: TREATMENT PLANS -->
  <div id="treats" class="screen">
    <div class="ph"><div><h1>&#129463; خطط العلاج</h1></div>
      <div class="pa"><button class="btn btn-o">&#128228; تصدير</button><button class="btn btn-p">+ خطة جديدة</button></div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(4,1fr)">
      <div class="sc bl"><div class="si">&#128203;</div><div class="sn"><h3>312</h3><p>نشطة</p></div></div>
      <div class="sc gr"><div class="si">&#10003;</div><div class="sn"><h3>1,205</h3><p>مكتملة</p></div></div>
      <div class="sc or"><div class="si">&#128176;</div><div class="sn"><h3>284,600</h3><p>إيرادات مستحقة</p></div></div>
      <div class="sc pu"><div class="si">&#129463;</div><div class="sn"><h3>4,891</h3><p>جلسة هذا الشهر</p></div></div>
    </div>
    <div class="card">
      <div class="ch"><h3>قائمة خطط العلاج</h3></div>
      <div class="cb">
        <div class="fb">
          <input placeholder="بحث..." style="width:200px">
          <select><option>كل الحالات</option><option>نشطة</option><option>مكتملة</option></select>
          <select><option>كل الخدمات</option><option>تقويم</option><option>زراعة</option><option>حشو</option></select>
        </div>
        <div class="tw"><table>
          <tr><th>المريض</th><th>الطبيب</th><th>الفرع</th><th>العلاج</th><th>الجلسات</th><th>التقدم</th><th>التكلفة</th><th>المستحق</th><th>الحالة</th><th></th></tr>
          <tr>
            <td><a href="#" onclick="nav('treat-detail',null);return false" style="color:var(--ac2);font-weight:600">أحمد محمد سعيد</a></td>
            <td>د. مريم الشافعي</td><td>المعادي</td>
            <td><span class="badge b-wn">تقويم كامل</span></td><td>4/6</td>
            <td><div class="pg" style="width:80px"><div class="pgb" style="background:var(--ok);width:67%"></div></div><small style="color:var(--txl)">67%</small></td>
            <td>6,000 ج</td><td style="color:var(--er);font-weight:600">1,200 ج</td>
            <td><span class="badge b-wn">نشطة</span></td><td><button class="btn btn-sm btn-o">عرض</button></td>
          </tr>
          <tr>
            <td><a href="#" style="color:var(--ac2);font-weight:600">محمود خالد</a></td>
            <td>د. سلمى رضا</td><td>الزمالك</td>
            <td><span class="badge b-pu">زراعة × 3</span></td><td>2/8</td>
            <td><div class="pg" style="width:80px"><div class="pgb" style="background:var(--inf);width:25%"></div></div><small style="color:var(--txl)">25%</small></td>
            <td>24,000 ج</td><td style="color:var(--er);font-weight:600">8,500 ج</td>
            <td><span class="badge b-wn">نشطة</span></td><td><button class="btn btn-sm btn-o">عرض</button></td>
          </tr>
          <tr>
            <td><a href="#" style="color:var(--ac2);font-weight:600">نهال إبراهيم</a></td>
            <td>د. كريم منصور</td><td>مدينة نصر</td>
            <td><span class="badge b-inf">حشو × 4</span></td><td>4/4</td>
            <td><div class="pg" style="width:80px"><div class="pgb" style="background:var(--ok);width:100%"></div></div><small style="color:var(--txl)">100%</small></td>
            <td>3,200 ج</td><td style="color:var(--ok);font-weight:600">0 ج</td>
            <td><span class="badge b-ok">مكتملة</span></td><td><button class="btn btn-sm btn-o">عرض</button></td>
          </tr>
        </table></div>
      </div>
    </div>
  </div>

  <!-- SCREEN 7: TREATMENT DETAIL + DENTAL CHART -->
  <div id="treat-detail" class="screen">
    <div class="ph"><div><h1>&#129463; خطة علاج — أحمد محمد سعيد</h1><p>PLAN-2026-0042 | د. مريم الشافعي</p></div>
      <div class="pa">
        <button class="btn btn-o" onclick="nav('treats',null)">&#8592; رجوع</button>
        <button class="btn btn-o">&#128424; عرض سعر</button>
        <button class="btn btn-p">+ بند جديد</button>
      </div>
    </div>
    <div class="g31">
      <div>
        <div class="card">
          <div class="ch"><h3>&#129463; خريطة الأسنان (انقر للتغيير)</h3></div>
          <div class="cb">
            <div class="dc">
              <div style="font-size:11px;color:var(--txl);margin-bottom:8px">الفك العلوي</div>
              <div class="dc-row">
                <svg class="th" onclick="toothClick(this,'18')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">18</text></svg>
                <svg class="th" onclick="toothClick(this,'17')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">17</text></svg>
                <svg class="th" onclick="toothClick(this,'16')" data-state="done" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e3f2fd" stroke="#64b5f6" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">16</text></svg>
                <svg class="th" onclick="toothClick(this,'15')" data-state="needs" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#ffebee" stroke="#e57373" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">15</text></svg>
                <svg class="th" onclick="toothClick(this,'14')" data-state="needs" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#ffebee" stroke="#e57373" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">14</text></svg>
                <svg class="th" onclick="toothClick(this,'13')" data-state="inprogress" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#fff8e1" stroke="#ffb74d" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">13</text></svg>
                <svg class="th" onclick="toothClick(this,'12')" data-state="inprogress" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#fff8e1" stroke="#ffb74d" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">12</text></svg>
                <svg class="th" onclick="toothClick(this,'11')" data-state="done" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e3f2fd" stroke="#64b5f6" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">11</text></svg>
                <div style="width:8px"></div>
                <svg class="th" onclick="toothClick(this,'21')" data-state="done" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e3f2fd" stroke="#64b5f6" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">21</text></svg>
                <svg class="th" onclick="toothClick(this,'22')" data-state="inprogress" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#fff8e1" stroke="#ffb74d" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">22</text></svg>
                <svg class="th" onclick="toothClick(this,'23')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">23</text></svg>
                <svg class="th" onclick="toothClick(this,'24')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">24</text></svg>
                <svg class="th" onclick="toothClick(this,'25')" data-state="needs" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#ffebee" stroke="#e57373" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">25</text></svg>
                <svg class="th" onclick="toothClick(this,'26')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">26</text></svg>
                <svg class="th" onclick="toothClick(this,'27')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">27</text></svg>
                <svg class="th" onclick="toothClick(this,'28')" data-state="healthy" width="30" height="38"><rect x="2" y="6" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/><text x="15" y="38" class="tooth-number">28</text></svg>
              </div>
              <div style="height:6px;text-align:center;border:1px dashed var(--bd);margin:4px 8px"></div>
              <div class="dc-row">
                <svg class="th" onclick="toothClick(this,'48')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">48</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'47')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">47</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'46')" data-state="done" width="30" height="38"><text x="15" y="10" class="tooth-number">46</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e3f2fd" stroke="#64b5f6" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'45')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">45</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'44')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">44</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'43')" data-state="needs" width="30" height="38"><text x="15" y="10" class="tooth-number">43</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#ffebee" stroke="#e57373" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'42')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">42</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'41')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">41</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <div style="width:8px"></div>
                <svg class="th" onclick="toothClick(this,'31')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">31</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'32')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">32</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'33')" data-state="inprogress" width="30" height="38"><text x="15" y="10" class="tooth-number">33</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#fff8e1" stroke="#ffb74d" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'34')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">34</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'35')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">35</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'36')" data-state="done" width="30" height="38"><text x="15" y="10" class="tooth-number">36</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e3f2fd" stroke="#64b5f6" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'37')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">37</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
                <svg class="th" onclick="toothClick(this,'38')" data-state="healthy" width="30" height="38"><text x="15" y="10" class="tooth-number">38</text><rect x="2" y="12" width="26" height="26" rx="5" fill="#e8f5e9" stroke="#81c784" stroke-width="1.5"/></svg>
              </div>
              <div style="font-size:11px;color:var(--txl);margin-top:8px">الفك السفلي</div>
              <div class="dc-leg">
                <div class="dl"><div class="dd" style="background:#e8f5e9;border:1px solid #81c784"></div>سليم</div>
                <div class="dl"><div class="dd" style="background:#ffebee;border:1px solid #e57373"></div>يحتاج علاج</div>
                <div class="dl"><div class="dd" style="background:#fff8e1;border:1px solid #ffb74d"></div>قيد العلاج</div>
                <div class="dl"><div class="dd" style="background:#e3f2fd;border:1px solid #64b5f6"></div>مكتمل</div>
              </div>
            </div>
          </div>
        </div>
        <div class="card">
          <div class="ch"><h3>بنود الخطة</h3></div>
          <div class="tw"><table>
            <tr><th>الأسنان</th><th>العلاج</th><th>الجلسات</th><th>التقدم</th><th>السعر</th><th>الحالة</th></tr>
            <tr><td>11، 21</td><td>تقويم ثابت</td><td>2/6</td><td><div class="pg" style="width:70px"><div class="pgb" style="background:var(--wn);width:33%"></div></div></td><td>3,000 ج</td><td><span class="badge b-wn">جارٍ</span></td></tr>
            <tr><td>16</td><td>حشو عصب + تاج</td><td>2/2</td><td><div class="pg" style="width:70px"><div class="pgb" style="background:var(--ok);width:100%"></div></div></td><td>1,800 ج</td><td><span class="badge b-ok">مكتمل</span></td></tr>
            <tr><td>15، 14</td><td>حشو ضوئي</td><td>0/1</td><td><div class="pg" style="width:70px"><div class="pgb" style="background:var(--er);width:0%"></div></div></td><td>700 ج</td><td><span class="badge b-sec">معلق</span></td></tr>
            <tr><td>46</td><td>حشو أملغم</td><td>1/1</td><td><div class="pg" style="width:70px"><div class="pgb" style="background:var(--ok);width:100%"></div></div></td><td>500 ج</td><td><span class="badge b-ok">مكتمل</span></td></tr>
          </table></div>
        </div>
      </div>
      <div>
        <div class="card">
          <div class="ch"><h3>ملخص الخطة</h3></div>
          <div class="cb">
            <ul class="il">
              <li><span class="lbl">المريض</span><span class="val">أحمد محمد سعيد</span></li>
              <li><span class="lbl">الطبيب</span><span class="val">د. مريم الشافعي</span></li>
              <li><span class="lbl">الفرع</span><span class="val">المعادي</span></li>
              <li><span class="lbl">تاريخ البدء</span><span class="val">10/01/2026</span></li>
            </ul>
            <div style="margin-top:12px;padding:12px;background:#f8fafc;border-radius:8px">
              <div style="display:flex;justify-content:space-between;margin-bottom:5px;font-size:13px"><span>إجمالي الخطة</span><strong>6,000 ج</strong></div>
              <div style="display:flex;justify-content:space-between;margin-bottom:5px;font-size:13px;color:var(--ok)"><span>مدفوع</span><strong>4,800 ج</strong></div>
              <div style="display:flex;justify-content:space-between;font-size:13px;color:var(--er);padding-top:6px;border-top:1px solid var(--bd)"><span>مستحق</span><strong>1,200 ج</strong></div>
            </div>
            <div style="margin-top:12px">
              <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:4px"><span>تقدم الإنجاز</span><span>67%</span></div>
              <div class="pg"><div class="pgb" style="background:var(--ok);width:67%"></div></div>
            </div>
            <div style="display:flex;gap:8px;margin-top:14px">
              <button class="btn btn-p" style="flex:1;justify-content:center">&#128179; تسجيل دفعة</button>
              <button class="btn btn-o" style="flex:1;justify-content:center">&#128424; طباعة</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 8: COMMUNICATIONS -->
  <div id="comms" class="screen">
    <div class="ph"><div><h1>&#128222; المكالمات والتواصل</h1><p>سجل كامل للتواصل مع المرضى والعملاء</p></div>
      <div class="pa"><button class="btn btn-p">+ تسجيل تواصل</button></div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(4,1fr)">
      <div class="sc bl"><div class="si">&#128222;</div><div class="sn"><h3>142</h3><p>مكالمات اليوم</p></div></div>
      <div class="sc gr"><div class="si">&#128172;</div><div class="sn"><h3>89</h3><p>واتساب</p></div></div>
      <div class="sc or"><div class="si">&#9203;</div><div class="sn"><h3>18</h3><p>في الانتظار رد</p></div></div>
      <div class="sc rd"><div class="si">&#128265;</div><div class="sn"><h3>11</h3><p>مكالمات فائتة</p></div></div>
    </div>
    <div class="g2">
      <div class="card">
        <div class="ch"><h3>سجل التواصل اليوم</h3>
          <div style="display:flex;gap:6px">
            <span class="badge b-ok">&#9632; وارد</span>
            <span class="badge b-inf">&#9632; صادر</span>
            <span class="badge b-er">&#9632; فائت</span>
            <span class="badge" style="background:rgba(37,211,102,.15);color:#128C7E">&#9632; واتساب</span>
          </div>
        </div>
        <div class="cb">
          <div class="ci2"><div class="cic c-in">&#128222;</div><div style="flex:1"><div class="cn2">أحمد محمد سعيد — PT-CAI-2026-0042</div><div class="cd">استفسار عن موعد الجلسة القادمة | 3 دقائق</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">10:32 ص</div><span class="badge b-ok" style="font-size:10px">حجز موعد</span></div></div>
          <div class="ci2"><div class="cic c-wa">&#128172;</div><div style="flex:1"><div class="cn2">نهال إبراهيم — واتساب</div><div class="cd">تأكيد موعد 9 يونيو | تم الإرسال تلقائياً</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">10:15 ص</div><span class="badge" style="background:rgba(37,211,102,.15);color:#128C7E;font-size:10px">مُرسل</span></div></div>
          <div class="ci2"><div class="cic c-ms">&#128265;</div><div style="flex:1"><div class="cn2">رقم جديد: 01055554444</div><div class="cd">مكالمة فائتة — لا يوجد في قاعدة البيانات</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">09:58 ص</div><button class="btn btn-sm btn-p">&#127919; Lead</button></div></div>
          <div class="ci2"><div class="cic c-out">&#128222;</div><div style="flex:1"><div class="cn2">خالد عمر — Lead</div><div class="cd">متابعة Recall — لم يرد | سيُعاد الاتصال غداً</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">09:40 ص</div><span class="badge b-wn" style="font-size:10px">لم يرد</span></div></div>
          <div class="ci2"><div class="cic c-wa">&#128172;</div><div style="flex:1"><div class="cn2">منى حسين — واتساب</div><div class="cd">تذكير موعد غداً الساعة 10:30 ص</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">09:00 ص</div><span class="badge" style="background:rgba(37,211,102,.15);color:#128C7E;font-size:10px">تلقائي</span></div></div>
          <div class="ci2"><div class="cic c-in">&#128222;</div><div style="flex:1"><div class="cn2">عمر فاروق — Lead جديد</div><div class="cd">استفسار تقويم أسنان — إنستجرام | 8 دقائق</div></div><div style="text-align:left"><div style="font-size:11px;color:var(--txl)">08:45 ص</div><span class="badge b-inf" style="font-size:10px">اهتمام</span></div></div>
        </div>
      </div>

      <div>
        <div class="card" style="margin-bottom:16px">
          <div class="ch"><h3>قوالب رسائل واتساب</h3><button class="btn btn-sm btn-p">+ قالب</button></div>
          <div class="cb">
            <div style="border:1px solid var(--bd);border-radius:8px;padding:12px;margin-bottom:8px">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
                <strong style="font-size:13px">تأكيد الموعد</strong>
                <span class="badge b-ok">نشط</span>
              </div>
              <div style="font-size:12px;color:var(--txl);background:#f8fafc;padding:8px;border-radius:6px;line-height:1.6">
                أهلاً {PatientName} &#128512;<br>
                نذكّرك بموعدك غداً {Date} الساعة {Time}<br>
                مع {DoctorName} في فرع {BranchName}<br>
                للتأكيد أرسل "نعم" &#128522;
              </div>
              <div style="margin-top:8px;display:flex;gap:6px"><button class="btn btn-sm btn-o">&#9998; تعديل</button><button class="btn btn-sm btn-p">&#9658; إرسال تجريبي</button></div>
            </div>
            <div style="border:1px solid var(--bd);border-radius:8px;padding:12px;margin-bottom:8px">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
                <strong style="font-size:13px">متابعة بعد الزيارة</strong>
                <span class="badge b-ok">نشط</span>
              </div>
              <div style="font-size:12px;color:var(--txl);background:#f8fafc;padding:8px;border-radius:6px;line-height:1.6">
                نشكرك {PatientName} على ثقتك &#10084;<br>
                نتمنى لك الشفاء العاجل<br>
                قيّم زيارتك: {FeedbackLink}
              </div>
            </div>
            <div style="border:1px solid var(--bd);border-radius:8px;padding:12px">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
                <strong style="font-size:13px">حملة Recall</strong>
                <span class="badge b-wn">6 أشهر</span>
              </div>
              <div style="font-size:12px;color:var(--txl);background:#f8fafc;padding:8px;border-radius:6px;line-height:1.6">
                مشتاقين ليك {PatientName} &#128512;<br>
                مرت 6 شهور على آخر زيارة<br>
                احجز موعدك: {BookingLink}
              </div>
            </div>
          </div>
        </div>

        <div class="card">
          <div class="ch"><h3>أداء اليوم</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>نورا — موظفة</span><span>42 مكالمة</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:84%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>ياسمين — موظفة</span><span>38 مكالمة</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:76%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>أحمد — موظف</span><span>30 مكالمة</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:60%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>هند — موظفة</span><span>32 مكالمة</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--pu, #9b59b6);width:64%"></div></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 9: TASKS -->
  <div id="tasks" class="screen">
    <div class="ph"><div><h1>&#10003; مهام المتابعة</h1><p>24 مهمة — 5 متأخرة</p></div>
      <div class="pa"><button class="btn btn-p">+ مهمة جديدة</button></div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(4,1fr)">
      <div class="sc rd"><div class="si">&#128680;</div><div class="sn"><h3>5</h3><p>متأخرة</p></div></div>
      <div class="sc or"><div class="si">&#9201;</div><div class="sn"><h3>12</h3><p>مستحقة اليوم</p></div></div>
      <div class="sc bl"><div class="si">&#128203;</div><div class="sn"><h3>7</h3><p>غداً</p></div></div>
      <div class="sc gr"><div class="si">&#10003;</div><div class="sn"><h3>18</h3><p>منجزة اليوم</p></div></div>
    </div>
    <div class="g2">
      <div class="card">
        <div class="ch"><h3>&#128680; مهام متأخرة</h3></div>
        <div class="cb">
          <div class="ti ov"><div class="tc"></div><div style="flex:1"><div class="tt">متابعة Lead — خالد عمر</div><div class="tm">&#128222; اتصال | استفسار زراعة | &#128197; كان 06/06</div></div><span class="badge b-er">متأخر 2 يوم</span></div>
          <div class="ti ov"><div class="tc"></div><div style="flex:1"><div class="tt">Recall — علي حسن عمر</div><div class="tm">&#128172; واتساب | لم يزر منذ 7 شهور | &#128197; كان 05/06</div></div><span class="badge b-er">متأخر 3 أيام</span></div>
          <div class="ti ov"><div class="tc"></div><div style="flex:1"><div class="tt">تحصيل دفعة — محمود خالد</div><div class="tm">&#128176; 8,500 ج مستحقة | &#128197; كان 04/06</div></div><span class="badge b-er">متأخر 4 أيام</span></div>
        </div>
      </div>
      <div class="card">
        <div class="ch"><h3>&#9201; مهام اليوم</h3></div>
        <div class="cb">
          <div class="ti"><div class="tc dn">&#10003;</div><div style="flex:1"><div class="tt" style="text-decoration:line-through;color:var(--txl)">تأكيد مواعيد الغد</div><div class="tm">تم الإرسال تلقائياً &#10003;</div></div><span class="badge b-ok">منجز</span></div>
          <div class="ti"><div class="tc"></div><div style="flex:1"><div class="tt">متابعة شكوى — نهال إبراهيم</div><div class="tm">&#9888; انتظار رد المريضة على الحل المقترح</div></div><span class="badge b-wn">عالي</span></div>
          <div class="ti"><div class="tc"></div><div style="flex:1"><div class="tt">متابعة Lead — منى حسين</div><div class="tm">&#127919; قريبة من الحجز — تحتاج عرض سعر مكتوب</div></div><span class="badge b-inf">متوسط</span></div>
          <div class="ti"><div class="tc"></div><div style="flex:1"><div class="tt">إرسال حملة Recall — 15 مريض</div><div class="tm">&#128172; واتساب | لم يزوروا منذ 6 شهور</div></div><span class="badge b-pr">مجدول 3م</span></div>
          <div class="ti"><div class="tc"></div><div style="flex:1"><div class="tt">تقرير أداء أسبوعي</div><div class="tm">&#128202; للإدارة | يستحق بنهاية اليوم</div></div><span class="badge b-sec">منخفض</span></div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 10: COMPLAINTS -->
  <div id="complaints" class="screen">
    <div class="ph"><div><h1>&#9888; الشكاوى</h1><p>3 شكاوى مفتوحة — يجب الحل خلال 24 ساعة</p></div>
      <div class="pa"><button class="btn btn-p">+ شكوى جديدة</button></div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(4,1fr)">
      <div class="sc rd"><div class="si">&#128680;</div><div class="sn"><h3>3</h3><p>مفتوحة</p></div></div>
      <div class="sc or"><div class="si">&#9201;</div><div class="sn"><h3>2</h3><p>قيد المعالجة</p></div></div>
      <div class="sc gr"><div class="si">&#10003;</div><div class="sn"><h3>41</h3><p>مُغلقة هذا الشهر</p></div></div>
      <div class="sc bl"><div class="si">&#9203;</div><div class="sn"><h3>14 ساعة</h3><p>متوسط وقت الحل</p></div></div>
    </div>
    <div class="g31">
      <div class="card">
        <div class="ch"><h3>قائمة الشكاوى</h3>
          <div style="display:flex;gap:6px">
            <select style="font-size:12px;border:1px solid var(--bd);border-radius:5px;padding:4px 8px;direction:rtl"><option>كل الحالات</option><option>مفتوحة</option><option>قيد المعالجة</option><option>مغلقة</option></select>
          </div>
        </div>
        <div class="cb">
          <div class="cmp hi">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px">
              <div>
                <div style="font-weight:700;font-size:14px">&#128680; طويل الانتظار — نهال إبراهيم</div>
                <div style="font-size:12px;color:var(--txl);margin-top:2px">CMP-2026-003 | فرع مدينة نصر | منذ 3 ساعات</div>
              </div>
              <span class="badge b-er">عالي</span>
            </div>
            <div style="font-size:13px;margin-bottom:10px;color:var(--tx)">"انتظرت أكثر من ساعة ونصف بدون أي تبرير من الاستقبال، وهذا غير مقبول"</div>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span class="badge b-er">&#128308; مفتوحة</span>
              <div style="display:flex;gap:6px">
                <button class="btn btn-sm btn-o">&#9998; رد</button>
                <button class="btn btn-sm btn-d">&#10008; إغلاق</button>
              </div>
            </div>
          </div>
          <div class="cmp me">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px">
              <div>
                <div style="font-weight:700;font-size:14px">&#129326; جودة الخدمة — محمد سالم</div>
                <div style="font-size:12px;color:var(--txl);margin-top:2px">CMP-2026-002 | فرع الزمالك | منذ يوم</div>
              </div>
              <span class="badge b-wn">متوسط</span>
            </div>
            <div style="font-size:13px;margin-bottom:10px">"الطبيب لم يشرح خطة العلاج بشكل كافٍ"</div>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span class="badge b-wn">&#9654; قيد المعالجة</span>
              <div style="display:flex;gap:6px"><button class="btn btn-sm btn-o">متابعة</button></div>
            </div>
          </div>
          <div class="cmp lo">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px">
              <div>
                <div style="font-weight:700;font-size:14px">&#128176; خلاف في السعر — رانيا محمود</div>
                <div style="font-size:12px;color:var(--txl);margin-top:2px">CMP-2026-001 | فرع المعادي | منذ 2 يوم</div>
              </div>
              <span class="badge b-inf">منخفض</span>
            </div>
            <div style="font-size:13px;margin-bottom:10px">"السعر المدفوع يختلف عن عرض السعر الأولي"</div>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span class="badge b-wn">&#9654; قيد المعالجة</span>
              <div style="display:flex;gap:6px"><button class="btn btn-sm btn-s">&#10003; إغلاق</button></div>
            </div>
          </div>
        </div>
      </div>
      <div>
        <div class="card" style="margin-bottom:16px">
          <div class="ch"><h3>توزيع الشكاوى</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>طويل الانتظار</span><span>14</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--er);width:34%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>جودة الخدمة</span><span>11</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:27%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>خلاف السعر</span><span>8</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:20%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>النظافة</span><span>5</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:12%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>أخرى</span><span>3</span></div><div class="hb-tr"><div class="hb-fl" style="background:#9b59b6;width:7%"></div></div></div>
          </div>
        </div>
        <div class="card">
          <div class="ch"><h3>مؤشرات الجودة</h3></div>
          <div class="cb">
            <ul class="il">
              <li><span class="lbl">متوسط وقت الحل</span><span class="val">14 ساعة</span></li>
              <li><span class="lbl">نسبة الحل في 24 ساعة</span><span class="val" style="color:var(--ok)">78%</span></li>
              <li><span class="lbl">رضا بعد الإغلاق</span><span class="val" style="color:var(--ok)">4.1 / 5</span></li>
              <li><span class="lbl">معدل الشكاوى / 100 موعد</span><span class="val">2.4</span></li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 11: FEEDBACK -->
  <div id="feedback" class="screen">
    <div class="ph"><div><h1>&#11088; التقييمات</h1><p>قياس رضا المرضى وجودة الخدمة</p></div>
      <div class="pa"><button class="btn btn-o">&#128228; تصدير</button><button class="btn btn-p">&#128172; إرسال رابط تقييم</button></div>
    </div>
    <div class="sg" style="grid-template-columns:repeat(4,1fr)">
      <div class="sc gr"><div class="si">&#11088;</div><div class="sn"><h3>4.3</h3><p>متوسط عام</p><div class="sts" style="font-size:14px">&#9733;&#9733;&#9733;&#9733;&#9734;</div></div></div>
      <div class="sc bl"><div class="si">&#128203;</div><div class="sn"><h3>847</h3><p>تقييم هذا الشهر</p></div></div>
      <div class="sc rd"><div class="si">&#128308;</div><div class="sn"><h3>23</h3><p>تقييم 1-2 نجمة</p><div class="sc-dn">يحتاج متابعة</div></div></div>
      <div class="sc or"><div class="si">&#128516;</div><div class="sn"><h3>89%</h3><p>راضون (4-5 نجوم)</p></div></div>
    </div>
    <div class="g31">
      <div class="card">
        <div class="ch"><h3>آخر التقييمات</h3></div>
        <div class="cb">
          <div style="display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid var(--bd)">
            <div class="avl" style="background:var(--ok)">أح</div>
            <div style="flex:1">
              <div style="font-weight:600">أحمد محمد سعيد</div>
              <div class="sts">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
              <div style="font-size:12px;color:var(--tx);margin-top:4px">"الدكتورة مريم ممتازة، الخدمة رائعة"</div>
            </div>
            <div style="text-align:left;font-size:11px;color:var(--txl)">08/06<br>د. مريم</div>
          </div>
          <div style="display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid var(--bd);background:rgba(231,76,60,.03)">
            <div class="avl" style="background:var(--er)">نه</div>
            <div style="flex:1">
              <div style="font-weight:600">نهال إبراهيم &#128680;</div>
              <div style="color:#e74c3c">&#9733;&#9734;&#9734;&#9734;&#9734;</div>
              <div style="font-size:12px;color:var(--er);margin-top:4px">"انتظرت ساعة ونصف قبل الدخول"</div>
              <div style="margin-top:6px"><button class="btn btn-sm btn-d">&#128222; متابعة عاجلة</button></div>
            </div>
            <div style="text-align:left;font-size:11px;color:var(--txl)">07/06<br>د. كريم<br><span class="badge b-er" style="font-size:10px">بدون رد</span></div>
          </div>
          <div style="display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid var(--bd)">
            <div class="avl" style="background:#9b59b6">مح</div>
            <div style="flex:1">
              <div style="font-weight:600">محمود خالد</div>
              <div class="sts">&#9733;&#9733;&#9733;&#9733;&#9734;</div>
              <div style="font-size:12px;color:var(--tx);margin-top:4px">"جيد بشكل عام لكن الانتظار طويل"</div>
            </div>
            <div style="text-align:left;font-size:11px;color:var(--txl)">06/06<br>د. سلمى<br><span class="badge b-ok" style="font-size:10px">تم الرد</span></div>
          </div>
          <div style="display:flex;align-items:center;gap:14px;padding:14px 0">
            <div class="avl" style="background:var(--ok)">فا</div>
            <div style="flex:1">
              <div style="font-weight:600">فاطمة أحمد</div>
              <div class="sts">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
              <div style="font-size:12px;color:var(--tx);margin-top:4px">"أفضل مركز أسنان زرته في حياتي!"</div>
            </div>
            <div style="text-align:left;font-size:11px;color:var(--txl)">05/06<br>د. كريم</div>
          </div>
        </div>
      </div>

      <div>
        <div class="card" style="margin-bottom:16px">
          <div class="ch"><h3>متوسط تقييم الفروع</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>فرع المعادي</span><span style="color:var(--ok)">4.5 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:90%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>فرع الزمالك</span><span style="color:var(--ok)">4.3 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:86%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>فرع مدينة نصر</span><span style="color:var(--wn)">4.0 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:80%"></div></div></div>
          </div>
        </div>
        <div class="card">
          <div class="ch"><h3>تقييم الأطباء</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>د. مريم الشافعي</span><span style="color:var(--ok)">4.7 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:94%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>د. سلمى رضا</span><span style="color:var(--ok)">4.5 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:90%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>د. كريم منصور</span><span style="color:var(--wn)">4.1 &#9733;</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:82%"></div></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 12: REPORTS -->
  <div id="reports" class="screen">
    <div class="ph"><div><h1>&#128202; التقارير</h1><p>تحليلات شاملة لجميع الفروع</p></div>
      <div class="pa"><button class="btn btn-o">&#128228; تصدير PDF</button><button class="btn btn-o">&#128200; Excel</button></div>
    </div>
    <div class="tabs rep-tabs">
      <div class="tab active" id="r-t1" onclick="switchTab('r-t1','r-p1','rep-tabs')">&#128197; المواعيد</div>
      <div class="tab" id="r-t2" onclick="switchTab('r-t2','r-p2','rep-tabs')">&#127919; Leads والتحويل</div>
      <div class="tab" id="r-t3" onclick="switchTab('r-t3','r-p3','rep-tabs')">&#128100; أداء الموظفين</div>
      <div class="tab" id="r-t4" onclick="switchTab('r-t4','r-p4','rep-tabs')">&#128176; الإيرادات</div>
    </div>

    <!-- Tab 1: Appointments -->
    <div class="tp active" id="r-p1">
      <div class="fb">
        <input type="date" value="2026-06-01">
        <input type="date" value="2026-06-08">
        <select><option>كل الفروع</option><option>المعادي</option><option>مدينة نصر</option></select>
        <select><option>كل الأطباء</option></select>
        <button class="btn btn-p">&#128269; تطبيق</button>
      </div>
      <div class="sg" style="grid-template-columns:repeat(5,1fr)">
        <div class="sc bl"><div class="si">&#128197;</div><div class="sn"><h3>352</h3><p>إجمالي</p></div></div>
        <div class="sc gr"><div class="si">&#10003;</div><div class="sn"><h3>294</h3><p>مكتملة (83%)</p></div></div>
        <div class="sc rd"><div class="si">&#10007;</div><div class="sn"><h3>31</h3><p>إلغاء</p></div></div>
        <div class="sc or"><div class="si">&#128268;</div><div class="sn"><h3>27</h3><p>غياب (8%)</p></div></div>
        <div class="sc pu"><div class="si">&#128260;</div><div class="sn"><h3>14</h3><p>إعادة جدولة</p></div></div>
      </div>
      <div class="g2">
        <div class="card">
          <div class="ch"><h3>المواعيد اليومية</h3></div>
          <div class="cb">
            <div class="bc">
              <div class="bi"><div class="bv">38</div><div class="bf" style="background:var(--inf);height:63%"></div><div class="bl2">أحد</div></div>
              <div class="bi"><div class="bv">52</div><div class="bf" style="background:var(--inf);height:87%"></div><div class="bl2">اثن</div></div>
              <div class="bi"><div class="bv">45</div><div class="bf" style="background:var(--inf);height:75%"></div><div class="bl2">ثلا</div></div>
              <div class="bi"><div class="bv">60</div><div class="bf" style="background:var(--ac2);height:100%"></div><div class="bl2">أرب</div></div>
              <div class="bi"><div class="bv">47</div><div class="bf" style="background:var(--inf);height:78%"></div><div class="bl2">خمي</div></div>
              <div class="bi"><div class="bv">30</div><div class="bf" style="background:rgba(52,152,219,.4);height:50%"></div><div class="bl2">جمع</div></div>
            </div>
          </div>
        </div>
        <div class="card">
          <div class="ch"><h3>No-Show حسب الطبيب</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>د. مريم الشافعي</span><span style="color:var(--ok)">4% — ممتاز</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:4%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>د. سلمى رضا</span><span style="color:var(--ok)">6%</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:6%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>د. كريم منصور</span><span style="color:var(--wn)">14% — يحتاج مراجعة</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:14%"></div></div></div>
          </div>
        </div>
      </div>
    </div>

    <!-- Tab 2: Leads -->
    <div class="tp" id="r-p2">
      <div class="sg" style="grid-template-columns:repeat(4,1fr)">
        <div class="sc bl"><div class="si">&#127919;</div><div class="sn"><h3>156</h3><p>Leads هذا الشهر</p></div></div>
        <div class="sc gr"><div class="si">&#128100;</div><div class="sn"><h3>68</h3><p>تحويل (44%)</p></div></div>
        <div class="sc or"><div class="si">&#9203;</div><div class="sn"><h3>2.4 يوم</h3><p>متوسط وقت التحويل</p></div></div>
        <div class="sc rd"><div class="si">&#128176;</div><div class="sn"><h3>450 ج</h3><p>تكلفة اكتساب عميل</p></div></div>
      </div>
      <div class="g2">
        <div class="card">
          <div class="ch"><h3>أداء المصادر الإعلانية</h3></div>
          <div class="tw"><table>
            <tr><th>المصدر</th><th>Leads</th><th>تحويل</th><th>نسبة</th><th>تكلفة/عميل</th></tr>
            <tr><td>&#128279; فيسبوك</td><td>62</td><td>31</td><td style="color:var(--ok);font-weight:600">50%</td><td>380 ج</td></tr>
            <tr><td>&#128247; إنستجرام</td><td>38</td><td>18</td><td style="color:var(--ok)">47%</td><td>420 ج</td></tr>
            <tr><td>&#128269; جوجل</td><td>31</td><td>12</td><td style="color:var(--wn)">39%</td><td>610 ج</td></tr>
            <tr><td>&#128101; إحالة</td><td>25</td><td>7</td><td style="color:var(--er)">28%</td><td>0 ج</td></tr>
          </table></div>
        </div>
        <div class="card">
          <div class="ch"><h3>أداء موظفي CRM</h3></div>
          <div class="tw"><table>
            <tr><th>الموظف</th><th>Leads</th><th>تحويل</th><th>نسبة</th></tr>
            <tr><td>نورا أحمد</td><td>42</td><td>22</td><td style="color:var(--ok);font-weight:600">52%</td></tr>
            <tr><td>ياسمين علي</td><td>38</td><td>18</td><td style="color:var(--ok)">47%</td></tr>
            <tr><td>أحمد سعد</td><td>35</td><td>14</td><td style="color:var(--wn)">40%</td></tr>
            <tr><td>هند محمود</td><td>41</td><td>14</td><td style="color:var(--er)">34%</td></tr>
          </table></div>
        </div>
      </div>
    </div>

    <!-- Tab 3: Agent Performance -->
    <div class="tp" id="r-p3">
      <div class="tw"><table>
        <tr><th>الموظف</th><th>المكالمات الواردة</th><th>المكالمات الصادرة</th><th>الحجوزات</th><th>Leads محولة</th><th>متوسط وقت المكالمة</th><th>تقييم الجودة</th></tr>
        <tr><td><strong>نورا أحمد</strong></td><td>58</td><td>84</td><td style="font-weight:600;color:var(--ok)">22</td><td>22</td><td>4:32 د</td><td><span class="sts">&#9733;&#9733;&#9733;&#9733;&#9733;</span></td></tr>
        <tr><td><strong>ياسمين علي</strong></td><td>52</td><td>76</td><td style="font-weight:600;color:var(--ok)">18</td><td>18</td><td>5:10 د</td><td><span class="sts">&#9733;&#9733;&#9733;&#9733;&#9734;</span></td></tr>
        <tr><td><strong>أحمد سعد</strong></td><td>44</td><td>60</td><td>14</td><td>14</td><td>6:20 د</td><td><span class="sts">&#9733;&#9733;&#9733;&#9734;&#9734;</span></td></tr>
        <tr><td><strong>هند محمود</strong></td><td>48</td><td>71</td><td>14</td><td>14</td><td>5:45 د</td><td><span class="sts">&#9733;&#9733;&#9733;&#9734;&#9734;</span></td></tr>
      </table></div>
    </div>

    <!-- Tab 4: Revenue -->
    <div class="tp" id="r-p4">
      <div class="sg" style="grid-template-columns:repeat(4,1fr)">
        <div class="sc gr"><div class="si">&#128176;</div><div class="sn"><h3>284,600</h3><p>الشهر الحالي (ج)</p><div class="sc-up">&#8593; 18% عن الشهر السابق</div></div></div>
        <div class="sc bl"><div class="si">&#128176;</div><div class="sn"><h3>241,200</h3><p>الشهر السابق (ج)</p></div></div>
        <div class="sc or"><div class="si">&#128203;</div><div class="sn"><h3>96,400</h3><p>إيرادات مستحقة (ج)</p></div></div>
        <div class="sc pu"><div class="si">&#128101;</div><div class="sn"><h3>342 ج</h3><p>متوسط قيمة الزيارة</p></div></div>
      </div>
      <div class="g2">
        <div class="card">
          <div class="ch"><h3>إيرادات حسب الفرع</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>فرع المعادي</span><span style="font-weight:700">128,000 ج</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:78%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>فرع مدينة نصر</span><span style="font-weight:700">96,400 ج</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:59%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>فرع الزمالك</span><span style="font-weight:700">60,200 ج</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:37%"></div></div></div>
          </div>
        </div>
        <div class="card">
          <div class="ch"><h3>إيرادات حسب الخدمة</h3></div>
          <div class="cb">
            <div class="hb-it"><div class="hb-lb"><span>تقويم أسنان</span><span>98,400 ج (35%)</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--wn);width:35%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>زراعة أسنان</span><span>85,200 ج (30%)</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--pu,#9b59b6);width:30%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>حشو وعصب</span><span>56,800 ج (20%)</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--inf);width:20%"></div></div></div>
            <div class="hb-it"><div class="hb-lb"><span>تجميل وتبييض</span><span>44,200 ج (15%)</span></div><div class="hb-tr"><div class="hb-fl" style="background:var(--ok);width:15%"></div></div></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- SCREEN 13: SETTINGS -->
  <div id="settings" class="screen">
    <div class="ph"><div><h1>&#9881; الإعدادات</h1><p>إدارة الفروع والأطباء والخدمات والصلاحيات</p></div></div>
    <div class="tabs set-tabs">
      <div class="tab active" id="s-t1" onclick="switchTab('s-t1','s-p1','set-tabs')">&#127968; الفروع</div>
      <div class="tab" id="s-t2" onclick="switchTab('s-t2','s-p2','set-tabs')">&#129658; الأطباء</div>
      <div class="tab" id="s-t3" onclick="switchTab('s-t3','s-p3','set-tabs')">&#129534; الخدمات</div>
      <div class="tab" id="s-t4" onclick="switchTab('s-t4','s-p4','set-tabs')">&#128100; المستخدمون</div>
      <div class="tab" id="s-t5" onclick="switchTab('s-t5','s-p5','set-tabs')">&#9881; النظام</div>
    </div>

    <!-- Branches -->
    <div class="tp active" id="s-p1">
      <div class="card"><div class="ch"><h3>الفروع (3)</h3><button class="btn btn-p">+ فرع جديد</button></div>
        <div class="tw"><table>
          <tr><th>الكود</th><th>اسم الفرع</th><th>الهاتف</th><th>العنوان</th><th>المدير</th><th>المرضى</th><th>الحالة</th><th></th></tr>
          <tr><td><code>CAI</code></td><td><strong>فرع المعادي</strong></td><td>02-25001234</td><td>شارع النصر، المعادي</td><td>محمد علي</td><td>624</td><td><span class="badge b-ok">نشط</span></td><td><button class="btn btn-sm btn-o">&#9998; تعديل</button></td></tr>
          <tr><td><code>NSR</code></td><td><strong>فرع مدينة نصر</strong></td><td>02-26007890</td><td>شارع عباس العقاد</td><td>سارة حسن</td><td>748</td><td><span class="badge b-ok">نشط</span></td><td><button class="btn btn-sm btn-o">&#9998; تعديل</button></td></tr>
          <tr><td><code>ZML</code></td><td><strong>فرع الزمالك</strong></td><td>02-27352468</td><td>شارع 26 يوليو، الزمالك</td><td>أحمد رضا</td><td>470</td><td><span class="badge b-ok">نشط</span></td><td><button class="btn btn-sm btn-o">&#9998; تعديل</button></td></tr>
        </table></div>
      </div>
    </div>

    <!-- Doctors -->
    <div class="tp" id="s-p2">
      <div class="card"><div class="ch"><h3>الأطباء (6)</h3><button class="btn btn-p">+ طبيب جديد</button></div>
        <div class="tw"><table>
          <tr><th>الاسم</th><th>التخصص</th><th>الفرع</th><th>ساعات العمل</th><th>مرضاه</th><th>تقييمه</th><th>الحالة</th></tr>
          <tr><td><strong>د. مريم الشافعي</strong></td><td><span class="badge b-wn">تقويم</span></td><td>المعادي</td><td>الأحد-الخميس 9-5م</td><td>312</td><td><span class="sts">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 4.7</td><td><span class="badge b-ok">نشط</span></td></tr>
          <tr><td><strong>د. كريم منصور</strong></td><td><span class="badge b-inf">حشو وعصب</span></td><td>مدينة نصر</td><td>السبت-الأربعاء 10-6م</td><td>289</td><td><span class="sts">&#9733;&#9733;&#9733;&#9733;&#9734;</span> 4.1</td><td><span class="badge b-ok">نشط</span></td></tr>
          <tr><td><strong>د. سلمى رضا</strong></td><td><span class="badge b-pu">زراعة</span></td><td>الزمالك</td><td>الاثنين-الجمعة 9-4م</td><td>241</td><td><span class="sts">&#9733;&#9733;&#9733;&#9733;&#9734;</span> 4.5</td><td><span class="badge b-ok">نشط</span></td></tr>
        </table></div>
      </div>
    </div>

    <!-- Services -->
    <div class="tp" id="s-p3">
      <div class="card"><div class="ch"><h3>الخدمات (18)</h3><button class="btn btn-p">+ خدمة جديدة</button></div>
        <div class="tw"><table>
          <tr><th>الخدمة</th><th>الفئة</th><th>السعر الافتراضي</th><th>مدة الجلسة</th><th>الحالة</th></tr>
          <tr><td>تقويم ثابت — كاملة</td><td><span class="badge b-wn">تقويم</span></td><td>6,000 ج</td><td>60 دقيقة</td><td><span class="badge b-ok">نشطة</span></td></tr>
          <tr><td>زراعة سن واحد</td><td><span class="badge b-pu">زراعة</span></td><td>8,000 ج</td><td>90 دقيقة</td><td><span class="badge b-ok">نشطة</span></td></tr>
          <tr><td>حشو ضوئي</td><td><span class="badge b-inf">حشو</span></td><td>350 ج</td><td>30 دقيقة</td><td><span class="badge b-ok">نشطة</span></td></tr>
          <tr><td>تبييض ليزر</td><td><span class="badge b-ok">تجميل</span></td><td>2,500 ج</td><td>60 دقيقة</td><td><span class="badge b-ok">نشطة</span></td></tr>
          <tr><td>حشو عصب</td><td><span class="badge b-inf">حشو</span></td><td>800 ج</td><td>60 دقيقة</td><td><span class="badge b-ok">نشطة</span></td></tr>
        </table></div>
      </div>
    </div>

    <!-- Users -->
    <div class="tp" id="s-p4">
      <div class="card"><div class="ch"><h3>المستخدمون (12)</h3><button class="btn btn-p">+ مستخدم</button></div>
        <div class="tw"><table>
          <tr><th>الاسم</th><th>اسم المستخدم</th><th>الدور</th><th>الفرع</th><th>آخر دخول</th><th>الحالة</th></tr>
          <tr><td><strong>محمد علي</strong></td><td>m.ali</td><td><span class="badge b-er">مدير النظام</span></td><td>كل الفروع</td><td>08/06 10:30 ص</td><td><span class="badge b-ok">نشط</span></td></tr>
          <tr><td><strong>سارة حسن</strong></td><td>s.hassan</td><td><span class="badge b-wn">مدير فرع</span></td><td>مدينة نصر</td><td>08/06 09:15 ص</td><td><span class="badge b-ok">نشط</span></td></tr>
          <tr><td><strong>نورا أحمد</strong></td><td>n.ahmed</td><td><span class="badge b-inf">خدمة عملاء</span></td><td>المعادي</td><td>08/06 08:00 ص</td><td><span class="badge b-ok">نشط</span></td></tr>
          <tr><td><strong>ياسمين علي</strong></td><td>y.ali</td><td><span class="badge b-inf">خدمة عملاء</span></td><td>مدينة نصر</td><td>08/06 08:30 ص</td><td><span class="badge b-ok">نشط</span></td></tr>
        </table></div>
      </div>
    </div>

    <!-- System Settings -->
    <div class="tp" id="s-p5">
      <div class="g2">
        <div class="card"><div class="ch"><h3>إعدادات التذكيرات</h3></div>
          <div class="cb">
            <div class="set-item"><div class="set-info"><h4>تذكير 24 ساعة قبل الموعد</h4><p>إرسال واتساب تلقائياً</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>تذكير ساعتين قبل الموعد</h4><p>إرسال SMS</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>رسالة متابعة بعد الزيارة</h4><p>بعد 4 ساعات من الموعد</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>طلب تقييم</h4><p>بعد 24 ساعة من الزيارة</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>حملة Recall التلقائية</h4><p>كل 6 أشهر للمرضى الغائبين</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
          </div>
        </div>
        <div class="card"><div class="ch"><h3>إعدادات عامة</h3></div>
          <div class="cb">
            <div class="set-item"><div class="set-info"><h4>ضريبة القيمة المضافة</h4><p>تطبيق على الفواتير</p></div><label class="toggle"><input type="checkbox"><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>Audit Log</h4><p>تسجيل كل العمليات</p></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="set-item"><div class="set-info"><h4>تأكيد قبل حذف أي سجل</h4></div><label class="toggle"><input type="checkbox" checked><span class="toggle-sl"></span></label></div>
            <div class="fg" style="margin-top:14px"><label>مهلة جلسة الدخول (دقيقة)</label><input type="number" value="60"></div>
            <div class="fg" style="margin-top:10px"><label>حد تقييم التنبيه (نجوم)</label><input type="number" value="3"></div>
            <div style="margin-top:14px"><button class="btn btn-s" style="width:100%;justify-content:center">&#10003; حفظ الإعدادات</button></div>
          </div>
        </div>
      </div>
    </div>
  </div>

  </div><!-- end .pc -->
</div><!-- end .main -->
<script src="app.js"></script>
</body></html>
"""

with open(r"C:\inetpub\wwwroot\ALEXApp\dental_demo\index.html", "a", encoding="utf-8") as f:
    f.write(content)

print("Done!")

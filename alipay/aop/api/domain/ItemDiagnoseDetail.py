#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDiagnoseDetail(AlipayModel):
    hot_grade: Optional[str] = None
    hot_value: Optional[str] = None
    item_diagnose: Optional[str] = None
    item_diagnose_desc: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_price: Optional[str] = None
    rec_ninety_consume_uid_cnt: Optional[str] = None
    rec_ninety_rebuy_uid_cnt: Optional[str] = None
    rec_seven_sale_amt: Optional[str] = None
    rec_seven_sale_cnt: Optional[str] = None
    rec_sixty_consume_uid_cnt: Optional[str] = None
    rec_sixty_rebuy_uid_cnt: Optional[str] = None
    rec_thirty_consume_uid_cnt: Optional[str] = None
    rec_thirty_rebuy_uid_cnt: Optional[str] = None
    rec_thirty_sale_amt: Optional[str] = None
    rec_thirty_sale_cnt: Optional[str] = None
    report_date: Optional[str] = None

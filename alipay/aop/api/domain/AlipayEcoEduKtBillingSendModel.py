#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillSendExtInfo import BillSendExtInfo
from alipay.aop.api.domain.ChargeItems import ChargeItems
from alipay.aop.api.domain.UserDetails import UserDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtBillingSendModel(AlipayModel):
    amount: Optional[str] = None
    charge_bill_title: Optional[str] = None
    charge_item: Optional[List[ChargeItems]] = None
    charge_type: Optional[str] = None
    child_name: Optional[str] = None
    class_in: Optional[str] = None
    end_enable: Optional[str] = None
    ext_info: Optional[BillSendExtInfo] = None
    gmt_end: Optional[str] = None
    grade: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    school_no: Optional[str] = None
    school_pid: Optional[str] = None
    student_code: Optional[str] = None
    student_identify: Optional[str] = None
    users: Optional[List[UserDetails]] = None

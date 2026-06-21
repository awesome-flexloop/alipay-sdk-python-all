#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillSyncExtInfo import BillSyncExtInfo
from alipay.aop.api.domain.EduPayItems import EduPayItems
from alipay.aop.api.domain.UserDetails import UserDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEduKtBillingSyncModel(AlipayModel):
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    charge_items: Optional[List[EduPayItems]] = None
    city: Optional[str] = None
    current_class: Optional[str] = None
    current_grade: Optional[str] = None
    district: Optional[str] = None
    district_code: Optional[str] = None
    ext_info: Optional[BillSyncExtInfo] = None
    gmt_create: Optional[str] = None
    gmt_modify: Optional[str] = None
    gmt_paytime: Optional[str] = None
    isv_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    order_status: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_user_id: Optional[str] = None
    pay_user_open_id: Optional[str] = None
    province: Optional[str] = None
    school_code: Optional[str] = None
    school_external_id: Optional[str] = None
    school_name: Optional[str] = None
    school_pid: Optional[str] = None
    school_property: Optional[str] = None
    school_type: Optional[str] = None
    source: Optional[str] = None
    student_code: Optional[str] = None
    student_name: Optional[str] = None
    sub_orgname: Optional[str] = None
    sub_orgtype: Optional[str] = None
    sys_service_param: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
    title: Optional[str] = None
    trade_no: Optional[str] = None
    trans_currency: Optional[str] = None
    user: Optional[UserDetails] = None

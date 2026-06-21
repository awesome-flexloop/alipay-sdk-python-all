#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalNationalPayAuthInfo(AlipayModel):
    auth_no: Optional[str] = None
    auth_stas: Optional[str] = None
    auth_time: Optional[str] = None
    auth_url: Optional[str] = None
    insu_org: Optional[str] = None
    medical_card_id: Optional[str] = None
    medical_card_inst_id: Optional[str] = None
    medical_card_status: Optional[str] = None
    openapi_app_id: Optional[str] = None
    pay_auth_no: Optional[str] = None
    rels_medical_card_status: Optional[str] = None
    rels_pay_flag: Optional[str] = None
    rels_pay_user_name: Optional[str] = None
    req_biz_no: Optional[str] = None

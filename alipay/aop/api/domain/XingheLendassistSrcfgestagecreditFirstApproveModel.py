#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSrcfgestagecreditFirstApproveModel(AlipayModel):
    city: Optional[str] = None
    cust_manager_id_card: Optional[str] = None
    cust_manager_name: Optional[str] = None
    district: Optional[str] = None
    gov_enter_cert_no: Optional[str] = None
    gov_enter_name: Optional[str] = None
    ip_id: Optional[str] = None
    leader_flag: Optional[str] = None
    operator: Optional[str] = None
    operator_company: Optional[str] = None
    out_bsn_no: Optional[str] = None
    prod_code: Optional[str] = None
    provincial: Optional[str] = None
    social_security_image_id: Optional[str] = None
    user_id_card: Optional[str] = None
    user_name: Optional[str] = None
    user_phone: Optional[str] = None

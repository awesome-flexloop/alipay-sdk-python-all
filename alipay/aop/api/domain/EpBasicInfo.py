#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBasicInfo(AlipayModel):
    ep_address: Optional[str] = None
    ep_appr_date: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ep_open_to: Optional[str] = None
    ep_operate_scope: Optional[str] = None
    ep_reg_captial: Optional[str] = None
    ep_reg_no: Optional[str] = None
    ep_reg_org: Optional[str] = None
    ep_status: Optional[str] = None
    ep_type: Optional[str] = None
    establish_date: Optional[str] = None
    legal_person_name: Optional[str] = None
    one_id: Optional[str] = None

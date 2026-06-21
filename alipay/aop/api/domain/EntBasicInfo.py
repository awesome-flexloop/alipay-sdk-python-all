#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntBasicInfo(AlipayModel):
    address: Optional[str] = None
    appr_date: Optional[str] = None
    cancel_date: Optional[str] = None
    credit_code: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    es_date: Optional[str] = None
    fr_name: Optional[str] = None
    industry_code: Optional[str] = None
    industry_name: Optional[str] = None
    industry_phy_code: Optional[str] = None
    industry_phy_name: Optional[str] = None
    open_from: Optional[str] = None
    open_to: Optional[str] = None
    operate_scope: Optional[str] = None
    reg_cap: Optional[str] = None
    reg_cap_cur: Optional[str] = None
    reg_no: Optional[str] = None
    reg_org: Optional[str] = None
    revoke_date: Optional[str] = None

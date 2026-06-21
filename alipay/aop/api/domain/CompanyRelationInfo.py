#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyRelationInfo(AlipayModel):
    check_date: Optional[str] = None
    credit_code: Optional[str] = None
    ent_id: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    es_date: Optional[str] = None
    fr_name: Optional[str] = None
    reg_addr: Optional[str] = None
    reg_cap: Optional[str] = None
    reg_cap_cur: Optional[str] = None
    reg_no: Optional[str] = None
    rel_type_code: Optional[str] = None

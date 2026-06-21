#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpContactBaseInfo import EpContactBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpContactComplextInfo(AlipayModel):
    credit_code: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    ep_contact_info: Optional[List[EpContactBaseInfo]] = None
    es_date: Optional[str] = None
    fr_name: Optional[str] = None
    oprt_scope: Optional[str] = None
    reg_addr: Optional[str] = None
    reg_cap: Optional[str] = None
    reg_no: Optional[str] = None
    reg_org: Optional[str] = None

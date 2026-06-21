#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomerLeadsRelationResponse(AlipayModel):
    bd_nick_name: Optional[str] = None
    bd_work_no: Optional[str] = None
    bid: Optional[str] = None
    cid: Optional[str] = None
    customer_name: Optional[str] = None
    customer_short_name: Optional[str] = None
    dept_name: Optional[str] = None
    dept_no: Optional[str] = None
    id: Optional[str] = None
    leads_code: Optional[str] = None
    passport_id: Optional[str] = None
    passport_id_list: Optional[str] = None
    platform_uid: Optional[str] = None

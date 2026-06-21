#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinCustomerMemberQueryModel(AlipayModel):
    biz_product: Optional[str] = None
    map_id_type: Optional[str] = None
    map_id_value: Optional[str] = None
    member_id: Optional[str] = None
    member_role_type: Optional[str] = None

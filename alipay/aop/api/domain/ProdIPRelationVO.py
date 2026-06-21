#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProdIPRelationVO(AlipayModel):
    ip_alias_name: Optional[str] = None
    ip_belong_platform: Optional[str] = None
    ip_code: Optional[str] = None
    ip_name: Optional[str] = None
    ip_sub_type: Optional[str] = None
    ip_type: Optional[str] = None
    prod_code: Optional[str] = None
    prod_version: Optional[str] = None
    role_id: Optional[str] = None

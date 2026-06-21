#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserCert(AlipayModel):
    apply_time: Optional[str] = None
    certificate_id: Optional[str] = None
    ext_info: Optional[str] = None
    forest_id: Optional[str] = None
    ngo_name: Optional[str] = None
    planted: Optional[str] = None
    region: Optional[str] = None
    tree_name: Optional[str] = None
    type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdSeAppletQueryModel(AlipayModel):
    opt_type: Optional[str] = None
    param: Optional[str] = None
    partner_id: Optional[str] = None
    se_id: Optional[str] = None
    se_version: Optional[str] = None
    sub_opt_type: Optional[str] = None

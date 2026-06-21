#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncWallstreetOrgtaxinfoQueryModel(AlipayModel):
    org_code: Optional[str] = None
    org_id: Optional[str] = None
    purchaser_tax_no: Optional[str] = None

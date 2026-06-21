#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdNfcdkPartsModifyModel(AlipayModel):
    brand_id: Optional[str] = None
    tag_id: Optional[str] = None
    tag_sn: Optional[str] = None
    tuid: Optional[str] = None
    vin: Optional[str] = None

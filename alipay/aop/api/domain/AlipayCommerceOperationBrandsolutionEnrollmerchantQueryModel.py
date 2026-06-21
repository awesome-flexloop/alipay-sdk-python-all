#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBrandsolutionEnrollmerchantQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    pids: Optional[str] = None

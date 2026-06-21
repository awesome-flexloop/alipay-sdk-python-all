#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcrowdDmpcrowdBatchqueryModel(AlipayModel):
    name: Optional[str] = None
    principal_tag: Optional[str] = None
    type: Optional[str] = None

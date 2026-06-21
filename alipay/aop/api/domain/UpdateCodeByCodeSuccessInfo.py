#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCodeByCodeSuccessInfo(AlipayModel):
    source_item_code: Optional[str] = None

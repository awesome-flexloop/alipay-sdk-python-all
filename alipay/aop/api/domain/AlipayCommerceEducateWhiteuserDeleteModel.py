#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateWhiteuserDeleteModel(AlipayModel):
    inst_id: Optional[str] = None
    roster_id: Optional[str] = None
    white_type_id: Optional[str] = None

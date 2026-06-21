#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmInstanceCreateModel(AlipayModel):
    creator_id: Optional[str] = None
    description: Optional[str] = None
    external_id: Optional[str] = None
    name: Optional[str] = None

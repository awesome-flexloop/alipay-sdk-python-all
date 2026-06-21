#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExerciseItem(AlipayModel):
    desc: Optional[str] = None
    external_item_id: Optional[str] = None
    item_code: Optional[str] = None
    name: Optional[str] = None
    parent_item_code: Optional[str] = None

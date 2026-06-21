#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuoteTagDTO(AlipayModel):
    ext_props: Optional[str] = None
    name: Optional[str] = None
    obj_id: Optional[str] = None
    snapshot_date: Optional[str] = None
    tag_code: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjTagRequest(AlipayModel):
    obj_ids: Optional[str] = None
    obj_types: Optional[str] = None
    tag_codes: Optional[str] = None
    tag_groups: Optional[str] = None

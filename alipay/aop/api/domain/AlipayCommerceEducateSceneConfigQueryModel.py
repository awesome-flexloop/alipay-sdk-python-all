#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneConfigQueryModel(AlipayModel):
    school_id: Optional[str] = None
    school_std_code: Optional[str] = None

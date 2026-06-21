#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalkPathMetaData(AlipayModel):
    group_id: Optional[str] = None
    path_id: Optional[str] = None
    path_length: Optional[str] = None
    path_step_count: Optional[str] = None
    str_path_length: Optional[str] = None
    title: Optional[str] = None

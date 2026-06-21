#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNtaskSceneQueryModel(AlipayModel):
    batch_query_param: Optional[str] = None
    query_type: Optional[str] = None
    scene: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BPOpenApiAddSignContent import BPOpenApiAddSignContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessTaskAddsignModel(AlipayModel):
    add_sign_contents: Optional[List[BPOpenApiAddSignContent]] = None
    memo: Optional[str] = None
    node: Optional[str] = None
    operator_id: Optional[str] = None
    prev: Optional[str] = None
    puid: Optional[str] = None

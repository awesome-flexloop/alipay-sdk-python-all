#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoAppgrayOnlineModel(AlipayModel):
    gray_strategy: Optional[str] = None
    id: Optional[str] = None
    identity: Optional[MorphoIdentity] = None

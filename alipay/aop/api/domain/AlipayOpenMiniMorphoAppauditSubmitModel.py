#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoAppauditSubmitModel(AlipayModel):
    id: Optional[str] = None
    identity: Optional[MorphoIdentity] = None
    screen_shots: Optional[str] = None

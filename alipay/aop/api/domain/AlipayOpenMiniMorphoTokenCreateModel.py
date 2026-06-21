#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoTokenCreateModel(AlipayModel):
    aid: Optional[str] = None
    identity: Optional[MorphoIdentity] = None
    sid: Optional[str] = None

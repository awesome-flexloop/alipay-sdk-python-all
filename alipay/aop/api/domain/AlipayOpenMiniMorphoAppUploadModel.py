#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.domain.MorphoSource import MorphoSource
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoAppUploadModel(AlipayModel):
    id: Optional[str] = None
    identity: Optional[MorphoIdentity] = None
    source: Optional[MorphoSource] = None

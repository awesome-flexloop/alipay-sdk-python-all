#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoCreateApp import MorphoCreateApp
from alipay.aop.api.domain.MorphoCreateSource import MorphoCreateSource
from alipay.aop.api.domain.MorphoIdentity import MorphoIdentity
from alipay.aop.api.domain.MorphoTemplate import MorphoTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMorphoAppCreateModel(AlipayModel):
    application: Optional[MorphoCreateApp] = None
    identity: Optional[MorphoIdentity] = None
    source: Optional[MorphoCreateSource] = None
    template: Optional[MorphoTemplate] = None

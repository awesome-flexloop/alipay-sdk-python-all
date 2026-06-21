#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDossierNameMatchModel(AlipayModel):
    ep_name: Optional[str] = None
    ep_type_scope: Optional[str] = None

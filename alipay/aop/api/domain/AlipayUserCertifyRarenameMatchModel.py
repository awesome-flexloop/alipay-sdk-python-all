#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyRarenameMatchModel(AlipayModel):
    principal_id: Optional[str] = None
    scene: Optional[str] = None
    source_name: Optional[str] = None
    target_name: Optional[str] = None

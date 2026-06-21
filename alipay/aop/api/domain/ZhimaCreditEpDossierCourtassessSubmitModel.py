#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDossierCourtassessSubmitModel(AlipayModel):
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    scene_code: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None

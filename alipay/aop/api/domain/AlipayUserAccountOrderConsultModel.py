#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsultParams import ConsultParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountOrderConsultModel(AlipayModel):
    ext_info: Optional[ConsultParams] = None
    hid: Optional[str] = None
    logon_id: Optional[str] = None
    scene_code: Optional[str] = None

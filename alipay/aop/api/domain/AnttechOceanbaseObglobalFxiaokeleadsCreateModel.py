#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeCreateLeadsParams import FxiaokeCreateLeadsParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalFxiaokeleadsCreateModel(AlipayModel):
    fxiaoke_create_leads_request: Optional[FxiaokeCreateLeadsParams] = None

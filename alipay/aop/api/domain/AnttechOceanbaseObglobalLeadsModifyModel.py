#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeUpdateLeadsRequest import FxiaokeUpdateLeadsRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalLeadsModifyModel(AlipayModel):
    fxiaoke_update_leads_request: Optional[FxiaokeUpdateLeadsRequest] = None

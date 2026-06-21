#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DspCreative import DspCreative
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDspcreativeUploadModel(AlipayModel):
    biz_token: Optional[str] = None
    creatives: Optional[List[DspCreative]] = None
    dsp_id: Optional[str] = None

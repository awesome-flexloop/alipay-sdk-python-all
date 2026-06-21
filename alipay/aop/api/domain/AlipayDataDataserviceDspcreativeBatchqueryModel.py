#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DspCreativeQueryRequest import DspCreativeQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDspcreativeBatchqueryModel(AlipayModel):
    biz_token: Optional[str] = None
    creative_query_request: Optional[List[DspCreativeQueryRequest]] = None
    dsp_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneProdDataQueryParam import SceneProdDataQueryParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodDataBatchqueryModel(AlipayModel):
    app_seqno_list: Optional[List[SceneProdDataQueryParam]] = None

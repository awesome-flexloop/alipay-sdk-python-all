#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ModelQueryParam import ModelQueryParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingDataModelQueryModel(AlipayModel):
    model_query_param: Optional[List[ModelQueryParam]] = None
    model_uk: Optional[str] = None

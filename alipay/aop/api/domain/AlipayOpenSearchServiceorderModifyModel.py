#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SearchOrderCreateRequest import SearchOrderCreateRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchServiceorderModifyModel(AlipayModel):
    biz_data: Optional[SearchOrderCreateRequest] = None
    biz_type: Optional[str] = None
    opt_type: Optional[str] = None

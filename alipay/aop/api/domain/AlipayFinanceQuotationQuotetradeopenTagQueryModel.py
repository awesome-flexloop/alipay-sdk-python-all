#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ObjTagRequest import ObjTagRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinanceQuotationQuotetradeopenTagQueryModel(AlipayModel):
    obj_tag_request: Optional[ObjTagRequest] = None

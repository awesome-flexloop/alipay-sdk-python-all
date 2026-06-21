#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdConversionBatchqueryModel(AlipayModel):
    biz_token: Optional[str] = None
    conversion_id_list: Optional[str] = None
    conversion_type: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    principal_id: Optional[str] = None

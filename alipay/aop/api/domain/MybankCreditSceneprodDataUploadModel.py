#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodDataUploadModel(AlipayModel):
    app_seqno: Optional[str] = None
    data_config: Optional[str] = None
    data_content: Optional[str] = None
    org_code: Optional[str] = None
    product_code: Optional[str] = None

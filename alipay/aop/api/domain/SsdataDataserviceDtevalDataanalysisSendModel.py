#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceDtevalDataanalysisSendModel(AlipayModel):
    biz_number: Optional[str] = None
    biz_source: Optional[str] = None
    data_content: Optional[str] = None
    process_biz_type: Optional[str] = None

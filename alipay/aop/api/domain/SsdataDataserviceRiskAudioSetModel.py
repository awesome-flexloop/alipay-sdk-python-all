#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SsdataDataserviceRiskAudioSetModel(AlipayModel):
    creator: Optional[str] = None
    id_list: Optional[str] = None
    keyword_list: Optional[str] = None
    modifier: Optional[str] = None
    operate_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    risk_type: Optional[str] = None

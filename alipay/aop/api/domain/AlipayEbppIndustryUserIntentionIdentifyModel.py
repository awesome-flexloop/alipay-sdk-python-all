#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HistoryQueryAndAnswer import HistoryQueryAndAnswer
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryUserIntentionIdentifyModel(AlipayModel):
    history_list: Optional[List[HistoryQueryAndAnswer]] = None
    identity_id: Optional[str] = None
    query: Optional[str] = None
    session_id: Optional[str] = None

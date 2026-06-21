#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JoinPanelInfo import JoinPanelInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialInteractivecoreRoundstartSyncModel(AlipayModel):
    biz_token: Optional[str] = None
    join_panel_info: Optional[List[JoinPanelInfo]] = None
    msg_id: Optional[str] = None
    round_id: Optional[str] = None
    ts: Optional[str] = None

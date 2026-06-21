#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarLeadsBizstatusSyncModel(AlipayModel):
    leads_biz_code: Optional[str] = None
    leads_id: Optional[str] = None
    open_id: Optional[str] = None
    remark: Optional[str] = None
    scene_code: Optional[str] = None
    source_channel: Optional[str] = None
    user_id: Optional[str] = None

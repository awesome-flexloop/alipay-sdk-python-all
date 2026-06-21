#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OfflineTextQc import OfflineTextQc
from alipay.aop.api.domain.RealtimeTextQc import RealtimeTextQc
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsriskQualitycontrolSubmitModel(AlipayModel):
    biz_id: Optional[str] = None
    function_type: Optional[str] = None
    instance_code: Optional[str] = None
    nebula_id: Optional[str] = None
    offline_text_qc: Optional[OfflineTextQc] = None
    realtime_text_qc: Optional[RealtimeTextQc] = None
    recording_urls: Optional[str] = None
    skill_group_id: Optional[str] = None
    skill_group_type: Optional[str] = None
    tnt_inst_id: Optional[str] = None

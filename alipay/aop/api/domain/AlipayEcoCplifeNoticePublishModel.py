#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CplifeNoticeDetail import CplifeNoticeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeNoticePublishModel(AlipayModel):
    community_id_set: Optional[str] = None
    notice_details: Optional[CplifeNoticeDetail] = None

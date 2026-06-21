#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AIDongSubjectSyncDetail import AIDongSubjectSyncDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsSubjectBackstageSyncModel(AlipayModel):
    list: Optional[AIDongSubjectSyncDetail] = None

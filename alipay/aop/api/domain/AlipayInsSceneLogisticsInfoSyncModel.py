#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LogisticsSyncDataDTO import LogisticsSyncDataDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneLogisticsInfoSyncModel(AlipayModel):
    biz_no: Optional[str] = None
    isv_identity: Optional[str] = None
    mail_no: Optional[str] = None
    sync_data: Optional[LogisticsSyncDataDTO] = None
    sync_type: Optional[str] = None

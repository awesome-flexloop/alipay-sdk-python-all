#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignBatchcreativestatusModifyModel(AlipayModel):
    ids: Optional[str] = None
    operate_type: Optional[str] = None
    principal_tag: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignAppeaseBatchqueryModel(AlipayModel):
    action_type: Optional[str] = None
    mini_app_id: Optional[str] = None
    principal_tag: Optional[str] = None

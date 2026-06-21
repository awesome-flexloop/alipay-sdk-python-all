#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PublishConsultInfo import PublishConsultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingAssetPublishConsultModel(AlipayModel):
    biz_context: Optional[str] = None
    entity_id_type: Optional[str] = None
    open_id: Optional[str] = None
    publish_consult_infos: Optional[List[PublishConsultInfo]] = None
    user_id: Optional[str] = None

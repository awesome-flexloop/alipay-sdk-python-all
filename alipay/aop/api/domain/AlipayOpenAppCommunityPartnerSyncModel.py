#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommunityPartnerRelationDataSyncDTO import CommunityPartnerRelationDataSyncDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppCommunityPartnerSyncModel(AlipayModel):
    action: Optional[str] = None
    rela_type: Optional[str] = None
    source_channel: Optional[str] = None
    source_id: Optional[str] = None
    target_list: Optional[List[CommunityPartnerRelationDataSyncDTO]] = None

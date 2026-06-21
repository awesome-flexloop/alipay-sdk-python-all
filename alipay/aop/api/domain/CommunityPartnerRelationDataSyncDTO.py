#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityPartnerRelationDataSyncDTO(AlipayModel):
    rela_data: Optional[str] = None
    rela_expire: Optional[str] = None
    rela_status: Optional[str] = None
    target_id: Optional[str] = None

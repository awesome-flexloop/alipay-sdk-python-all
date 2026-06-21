#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FxiaokeOperateLeadsMemberParams import FxiaokeOperateLeadsMemberParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalLeadsmemberModifyModel(AlipayModel):
    fxiaoke_update_leads_member_request: Optional[FxiaokeOperateLeadsMemberParams] = None

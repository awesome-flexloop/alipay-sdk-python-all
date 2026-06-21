#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MallCardUpdate import MallCardUpdate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingMallMemberModifyModel(AlipayModel):
    card_info: Optional[MallCardUpdate] = None
    user_id: Optional[str] = None

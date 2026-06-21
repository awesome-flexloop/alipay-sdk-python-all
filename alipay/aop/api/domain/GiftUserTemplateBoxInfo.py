#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GiftTemplateAtmosphereBox import GiftTemplateAtmosphereBox
from alipay.aop.api.domain.GiftTemplateBackCoverBox import GiftTemplateBackCoverBox
from alipay.aop.api.domain.GiftTemplateBaseInfo import GiftTemplateBaseInfo
from alipay.aop.api.domain.GiftTemplateButtonBox import GiftTemplateButtonBox
from alipay.aop.api.domain.GiftTemplateFrontCoverBox import GiftTemplateFrontCoverBox
from alipay.aop.api.domain.GiftTemplateStoryBox import GiftTemplateStoryBox
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftUserTemplateBoxInfo(AlipayModel):
    atmosphere_box: Optional[GiftTemplateAtmosphereBox] = None
    back_cover_box: Optional[GiftTemplateBackCoverBox] = None
    base_info: Optional[GiftTemplateBaseInfo] = None
    button_box: Optional[GiftTemplateButtonBox] = None
    front_cover_box: Optional[GiftTemplateFrontCoverBox] = None
    story_box: Optional[GiftTemplateStoryBox] = None
    valid: Optional[str] = None
    valid_end_time: Optional[str] = None
    valid_start_time: Optional[str] = None

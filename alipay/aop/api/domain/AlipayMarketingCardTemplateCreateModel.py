#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaidOuterCardTemplateConfDTO import PaidOuterCardTemplateConfDTO
from alipay.aop.api.domain.PubChannelDTO import PubChannelDTO
from alipay.aop.api.domain.TemplateActionInfoDTO import TemplateActionInfoDTO
from alipay.aop.api.domain.TemplateBenefitInfoDTO import TemplateBenefitInfoDTO
from alipay.aop.api.domain.TemplateCardLevelConfDTO import TemplateCardLevelConfDTO
from alipay.aop.api.domain.TemplateColumnInfoDTO import TemplateColumnInfoDTO
from alipay.aop.api.domain.TemplateFieldRuleDTO import TemplateFieldRuleDTO
from alipay.aop.api.domain.TemplateFormConfig import TemplateFormConfig
from alipay.aop.api.domain.TemplateMdcodeNotifyConfDTO import TemplateMdcodeNotifyConfDTO
from alipay.aop.api.domain.TemplateOpenCardConfDTO import TemplateOpenCardConfDTO
from alipay.aop.api.domain.TemplateStyleInfoDTO import TemplateStyleInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardTemplateCreateModel(AlipayModel):
    access_version: Optional[str] = None
    biz_no_prefix: Optional[str] = None
    biz_no_suffix_len: Optional[str] = None
    card_action_list: Optional[List[TemplateActionInfoDTO]] = None
    card_level_conf: Optional[List[TemplateCardLevelConfDTO]] = None
    card_spec_tag: Optional[str] = None
    card_type: Optional[str] = None
    column_info_list: Optional[List[TemplateColumnInfoDTO]] = None
    field_rule_list: Optional[List[TemplateFieldRuleDTO]] = None
    mdcode_notify_conf: Optional[TemplateMdcodeNotifyConfDTO] = None
    open_card_conf: Optional[TemplateOpenCardConfDTO] = None
    paid_outer_card_conf: Optional[PaidOuterCardTemplateConfDTO] = None
    pub_channels: Optional[List[PubChannelDTO]] = None
    request_id: Optional[str] = None
    service_label_list: Optional[str] = None
    shop_ids: Optional[str] = None
    spi_app_id: Optional[str] = None
    template_benefit_info: Optional[List[TemplateBenefitInfoDTO]] = None
    template_form_config: Optional[TemplateFormConfig] = None
    template_style_info: Optional[TemplateStyleInfoDTO] = None
    write_off_type: Optional[str] = None

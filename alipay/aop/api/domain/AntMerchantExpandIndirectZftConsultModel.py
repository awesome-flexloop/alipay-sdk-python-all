#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.domain.DefaultSettleRule import DefaultSettleRule
from alipay.aop.api.domain.IndustryQualificationInfo import IndustryQualificationInfo
from alipay.aop.api.domain.MerchantInvoiceInfo import MerchantInvoiceInfo
from alipay.aop.api.domain.SettleCardInfo import SettleCardInfo
from alipay.aop.api.domain.SiteInfo import SiteInfo
from alipay.aop.api.domain.ZFTWithholdingInfo import ZFTWithholdingInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftConsultModel(AlipayModel):
    additional_cert_image: Optional[str] = None
    additional_cert_no: Optional[str] = None
    additional_cert_type: Optional[str] = None
    alias_name: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    binding_alipay_logon_id: Optional[str] = None
    biz_cards: Optional[List[SettleCardInfo]] = None
    business_address: Optional[AddressInfo] = None
    cert_image: Optional[str] = None
    cert_image_back: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    contact_infos: Optional[List[ContactInfo]] = None
    default_settle_rule: Optional[DefaultSettleRule] = None
    external_id: Optional[str] = None
    in_door_images: Optional[str] = None
    info_source_open_id: Optional[str] = None
    info_source_uid: Optional[str] = None
    invoice_info: Optional[MerchantInvoiceInfo] = None
    legal_cert_back_image: Optional[str] = None
    legal_cert_front_image: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_cert_type: Optional[str] = None
    legal_name: Optional[str] = None
    license_auth_letter_image: Optional[str] = None
    mcc: Optional[str] = None
    merchant_type: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_door_images: Optional[str] = None
    oversea_settle_account: Optional[str] = None
    oversea_settle_open_id: Optional[str] = None
    qualifications: Optional[List[IndustryQualificationInfo]] = None
    service: Optional[str] = None
    service_phone: Optional[str] = None
    sign_time_with_isv: Optional[str] = None
    sites: Optional[List[SiteInfo]] = None
    trade_scene: Optional[str] = None
    zft_withholding_info: Optional[ZFTWithholdingInfo] = None
